#!/usr/bin/env node
// Read-only walker for /srs:explore (CLAUDE.md §3). Logs in, follows a walk file, captures
// screenshots, visible fields, messages and dialogs. NEVER saves, submits or deletes anything.
//
// Usage:
//   node tools/observe/observe.mjs --project <slug> --walk <name>
//     reads  projects/<slug>/observation/walks/<name>.walk.json
//     writes projects/<slug>/observation/walks/<name>.result.json
//            projects/<slug>/observation/screens/<name>-<nn>-<label>.png
//
// Walk file: { "name": "...", "login": true, "steps": [ step, ... ] }
//   { "do": "goto",    "url": "{APP_URL}/some/page" }       relative "/x" = APP_URL + /x
//   { "do": "click",   "text": "Trade Finance" }            or "selector": "#id"; optional "frame": "<name|url part>"
//   { "do": "fill",    "selector": "#fastPath", "value": "4101" }   typing only — never followed by a save
//   { "do": "press",   "key": "Enter" }                     Enter is refused when the write-block is off
//   { "do": "select",  "selector": "#ccy", "option": "USD" }
//   { "do": "check",   "selector": "#useExistingDad" }      checkbox / radio — client side only
//   { "do": "capture", "label": "fp-4101-form" }            screenshot + field inventory + messages
//   { "do": "wait",    "ms": 1000 }
//   any step may carry "optional": true — then its failure does not stop the walk
//
// Guards — a refused step ends the walk and is recorded, never retried:
//   1. hosts:  every request's host must be allow-listed; others are aborted; a navigation away ends the walk
//   2. writes: OBSERVE_BLOCK_WRITES=true (default) aborts every non-GET/HEAD/OPTIONS request after login
//   3. clicks: a button/link whose text, value, title or aria-label is an action word (save, submit,
//              authorise, approve, delete, post, transfer, ...) is refused. Checkboxes, radios, selects
//              and plain menu links are allowed.
// Dialogs (alert/confirm) are recorded and DISMISSED (Cancel), never accepted.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');

export const ACTION_WORDS = /\b(save|submit|authori[sz]e|approve|reject|decline|delete|remove|post|posting|confirm|transfer|create|add new|update|modify|apply|execute|process|upload|import|send|pay|payment entry|realis[ez]e|reverse|reversal|cancel|close|ok|yes|proceed|finish|commit|generate|disburse|settle|book)\b/i;

export function loadEnv() {
  const env = {};
  const p = path.join(ROOT, '.env');
  if (fs.existsSync(p)) {
    for (const raw of fs.readFileSync(p, 'utf8').split(/\r?\n/)) {
      const line = raw.trim();
      if (!line || line.startsWith('#') || !line.includes('=')) continue;
      const i = line.indexOf('=');
      let v = line.slice(i + 1).trim();
      if (v.length >= 2 && v[0] === v.at(-1) && `"'`.includes(v[0])) v = v.slice(1, -1);
      env[line.slice(0, i).trim()] = v;
    }
  }
  for (const [k, v] of Object.entries(process.env)) if (/^(APP_|ALLOWED_|OBSERVE_)/.test(k)) env[k] = v;
  return env;
}

export function allowedHosts(env) {
  const hosts = new Set(['localhost', '127.0.0.1', '::1', '[::1]']);
  for (const k of ['APP_URL', 'APP_LOGIN_URL']) {
    try { if (env[k]) hosts.add(new URL(env[k]).hostname.toLowerCase()); } catch { /* ignore */ }
  }
  for (const h of (env.ALLOWED_HOSTS || '').split(',')) if (h.trim()) hosts.add(h.trim().toLowerCase());
  return hosts;
}

const mask = (s) => String(s ?? '')
  .replace(/eyJ[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}(\.[A-Za-z0-9_-]+)?/g, (m) => m.slice(0, 3) + '...<masked>');
const slug = (s) => String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 50);
// Never record the environment's URL itself: write the path only.
const pathOnly = (u) => { try { const x = new URL(u); return x.pathname + (x.search ? '?…' : ''); } catch { return '(invalid url)'; } };

function arg(name) {
  const i = process.argv.indexOf(`--${name}`);
  return i > 0 ? process.argv[i + 1] : undefined;
}

async function findLocator(page, step) {
  const frames = step.frame
    ? page.frames().filter((f) => f.name() === step.frame || f.url().includes(step.frame))
    : page.frames();
  for (const f of frames) {
    const loc = step.selector ? f.locator(step.selector) : f.getByText(step.text, { exact: !!step.exact });
    if (await loc.count().catch(() => 0)) return loc.first();
  }
  return null;
}

async function describe(loc) {
  return loc.evaluate((el) => ({
    tag: el.tagName.toLowerCase(),
    type: (el.getAttribute('type') || '').toLowerCase(),
    role: el.getAttribute('role') || '',
    words: [el.innerText, el.value, el.getAttribute('title'), el.getAttribute('aria-label'), el.getAttribute('alt')]
      .filter(Boolean).join(' ').trim().slice(0, 120),
  }));
}

async function inventory(page) {
  const out = [];
  for (const f of page.frames()) {
    const items = await f.evaluate(() => {
      const vis = (el) => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);
      const labelOf = (el) => {
        if (el.id) { const l = document.querySelector(`label[for="${CSS.escape(el.id)}"]`); if (l) return l.innerText.trim(); }
        if (el.getAttribute('aria-label')) return el.getAttribute('aria-label');
        const cell = el.closest('td');
        if (cell && cell.previousElementSibling) return cell.previousElementSibling.innerText.trim();
        const prev = el.previousElementSibling; if (prev && prev.innerText) return prev.innerText.trim();
        return '';
      };
      const fields = [...document.querySelectorAll('input, select, textarea, button, a[role=button]')]
        .filter((el) => vis(el) && (el.type || '') !== 'hidden')
        .slice(0, 200)
        .map((el) => ({
          label: labelOf(el).slice(0, 80), tag: el.tagName.toLowerCase(), type: el.type || '',
          name: el.name || '', id: el.id || '',
          required: el.required || el.getAttribute('aria-required') === 'true',
          maxlength: el.maxLength > 0 ? el.maxLength : null,
          readonly: !!el.readOnly, disabled: !!el.disabled,
          checked: ['checkbox', 'radio'].includes(el.type) ? el.checked : undefined,
          text: el.tagName === 'BUTTON' || el.type === 'submit' || el.type === 'button' ? (el.innerText || el.value || '').trim().slice(0, 60) : undefined,
          options: el.tagName === 'SELECT' ? [...el.options].slice(0, 30).map((o) => o.text.trim()) : undefined,
        }));
      const messages = [...document.querySelectorAll('[role=alert], .error, .errors, .validation, .message, [class*=error], [class*=Error], [class*=valid], [class*=msg]')]
        .filter(vis).map((e) => e.innerText.trim()).filter(Boolean).slice(0, 20);
      const headings = [...document.querySelectorAll('h1,h2,h3,legend,.title,.header')].filter(vis)
        .map((e) => e.innerText.trim()).filter(Boolean).slice(0, 20);
      return { title: document.title, headings, fields, messages };
    }).catch(() => null);
    if (items) out.push({ frame: f.name() || (f === page.mainFrame() ? '(main)' : '(unnamed)'), path: pathOnly(f.url()), ...items });
  }
  return out;
}

async function login(page, env, log) {
  const url = env.APP_LOGIN_URL || env.APP_URL;
  await page.goto(url, { waitUntil: 'domcontentloaded' });
  const user = env.APP_LOGIN_USER_SELECTOR || 'input[type=text], input[type=email], input:not([type])';
  const pass = env.APP_LOGIN_PASSWORD_SELECTOR || 'input[type=password]';
  await page.locator(user).first().fill(env.APP_USER || '');
  await page.locator(pass).first().fill(env.APP_PASSWORD || '');
  if (env.APP_LOGIN_SUBMIT_SELECTOR) await page.locator(env.APP_LOGIN_SUBMIT_SELECTOR).first().click();
  else await page.locator(pass).first().press('Enter');
  await page.waitForLoadState('networkidle', { timeout: 30000 }).catch(() => {});
  log.push({ step: 'login', ok: true, path: pathOnly(page.url()) });
}

export async function run({ project, walkName, env = loadEnv(), headless = true }) {
  const projDir = path.join(ROOT, 'projects', project);
  const walkFile = path.join(projDir, 'observation', 'walks', `${walkName}.walk.json`);
  const walk = JSON.parse(fs.readFileSync(walkFile, 'utf8'));
  const screens = path.join(projDir, 'observation', 'screens');
  fs.mkdirSync(screens, { recursive: true });
  if (/prod/i.test(env.APP_ENV_NAME || '')) throw new Error('APP_ENV_NAME contains "prod" — refused');
  const hosts = allowedHosts(env);
  const blockWrites = (env.OBSERVE_BLOCK_WRITES ?? 'true').toLowerCase() !== 'false';
  const result = { walk: walk.name || walkName, started: new Date().toISOString(), blockWrites,
    steps: [], captures: [], blocked: [], dialogs: [], console: [], stopped: null };

  const browser = await chromium.launch({ headless });
  const ctx = await browser.newContext({ ignoreHTTPSErrors: (env.APP_IGNORE_HTTPS_ERRORS ?? 'true') === 'true',
    viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  let loggingIn = false;

  await ctx.route('**/*', (route) => {
    const req = route.request();
    let host = '';
    try { host = new URL(req.url()).hostname.toLowerCase(); } catch { /* data: etc */ }
    if (host && !hosts.has(host)) {
      result.blocked.push({ why: 'host not allow-listed', method: req.method(), host });
      if (req.isNavigationRequest() && req.frame() === page.mainFrame()) result.stopped = result.stopped || `navigation to a host that is not allow-listed (${host})`;
      return route.abort();
    }
    if (blockWrites && !loggingIn && !['GET', 'HEAD', 'OPTIONS'].includes(req.method())) {
      result.blocked.push({ why: 'write blocked (read-only)', method: req.method(), path: pathOnly(req.url()) });
      // A blocked form submit answered 204 keeps the browser on the current screen (no error page);
      // a blocked background call is aborted, so the screen can never show a fake "saved".
      return req.isNavigationRequest() ? route.fulfill({ status: 204, body: '' }) : route.abort();
    }
    return route.continue();
  });
  page.on('dialog', async (d) => { result.dialogs.push({ type: d.type(), message: mask(d.message()) }); await d.dismiss().catch(() => {}); });
  page.on('console', (m) => { if (m.type() === 'error') result.console.push(mask(m.text()).slice(0, 200)); });

  try {
    if (walk.login !== false) {
      loggingIn = true;
      await login(page, env, result.steps);
      loggingIn = false;
    }
    let n = 0;
    for (const step of walk.steps || []) {
      if (result.stopped) break;
      const rec = { do: step.do, label: step.label, text: step.text, selector: step.selector };
      try {
        if (step.do === 'goto') {
          const base = env.APP_URL.replace(/\/$/, '');
          const u = step.url.replace('{APP_URL}', base);
          const full = u.startsWith('/') ? base + u : u;
          if (!hosts.has(new URL(full).hostname.toLowerCase())) throw new Error('goto host not allow-listed');
          await page.goto(full, { waitUntil: 'domcontentloaded' });
          rec.path = pathOnly(page.url());
        } else if (['click', 'check', 'fill', 'select'].includes(step.do)) {
          const loc = await findLocator(page, step);
          if (!loc) throw new Error('element not found');
          const d = await describe(loc);
          const toggle = ['checkbox', 'radio'].includes(d.type) || d.tag === 'select' || d.tag === 'option';
          if (step.do === 'click' && !toggle && ACTION_WORDS.test(d.words)) {
            result.stopped = `REFUSED click on "${d.words}" — an action word; read-only walk (CLAUDE.md §3)`;
            rec.refused = true;
          } else if (step.do === 'click') await loc.click();
          else if (step.do === 'check') {
            if (!toggle) throw new Error('check is only for checkboxes/radios');
            await loc.check();
          } else if (step.do === 'fill') await loc.fill(String(step.value ?? ''));
          else if (step.do === 'select') await loc.selectOption({ label: step.option });
          await page.waitForLoadState('domcontentloaded').catch(() => {});
        } else if (step.do === 'press') {
          if (step.key === 'Enter' && !blockWrites) throw new Error('Enter refused: write-block is off, Enter could submit a form');
          await page.keyboard.press(step.key);
          await page.waitForLoadState('domcontentloaded').catch(() => {});
        } else if (step.do === 'wait') {
          await page.waitForTimeout(Math.min(Number(step.ms) || 500, 15000));
        } else if (step.do === 'capture') {
          n += 1;
          const file = `${slug(walk.name || walkName)}-${String(n).padStart(2, '0')}-${slug(step.label || 'screen')}.png`;
          await page.screenshot({ path: path.join(screens, file), fullPage: true });
          result.captures.push({ n, label: step.label, screenshot: `observation/screens/${file}`, path: pathOnly(page.url()), frames: await inventory(page) });
          rec.screenshot = file;
        } else throw new Error(`unknown step "${step.do}"`);
        rec.ok = !rec.refused;
      } catch (e) {
        rec.ok = false;
        rec.error = mask(e.message).split('\n')[0].slice(0, 200);
        // A failed step stops the walk (later steps would run on the wrong screen) unless marked optional.
        if (!step.optional) result.stopped = result.stopped || `step ${result.steps.length} (${step.do}) failed: ${rec.error}`;
      }
      result.steps.push(rec);
    }
  } catch (e) {
    result.stopped = result.stopped || `error: ${mask(e.message).split('\n')[0]}`;
  } finally {
    result.finished = new Date().toISOString();
    fs.writeFileSync(path.join(projDir, 'observation', 'walks', `${walkName}.result.json`), JSON.stringify(result, null, 2));
    await browser.close();
  }
  return result;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const project = arg('project');
  const walkName = arg('walk');
  if (!project || !walkName) {
    console.error('Usage: node tools/observe/observe.mjs --project <slug> --walk <name>');
    process.exit(2);
  }
  const env = loadEnv();
  if (!env.APP_URL) { console.error('APP_URL is empty — SRS only mode; nothing to observe'); process.exit(2); }
  run({ project, walkName, env, headless: process.argv.includes('--headed') ? false : true })
    .then((r) => {
      const failed = r.steps.filter((s) => !s.ok).length;
      console.log(`walk ${r.walk}: ${r.steps.length} steps, ${failed} failed, ${r.captures.length} captures, `
        + `${r.blocked.length} requests blocked, ${r.dialogs.length} dialogs${r.stopped ? `\nSTOPPED: ${r.stopped}` : ''}`);
      process.exit(r.stopped ? 1 : 0);
    })
    .catch((e) => { console.error(mask(e.message)); process.exit(1); });
}
