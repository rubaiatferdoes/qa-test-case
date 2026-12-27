#!/usr/bin/env node
// Self-test of the read-only guards — no real application needed.
// Starts a tiny local app (login form + a screen with a Save button and a form), runs a walk
// that tries to write, and checks that only the login POST ever reached the server.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { run } from './observe.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const PROJECT = '_selftest_observe';
const writes = [];

const LOGIN = `<form method="post" action="/login"><input type="text" name="u"><input type="password" name="p"><button>Sign in</button></form>`;
const SCREEN = `<h2>FP-9999 Demo</h2>
<form method="post" action="/save" id="f">
 <table><tr><td>Amount</td><td><input id="amt" name="amt" maxlength="18" required></td></tr>
 <tr><td>Use existing account</td><td><input type="checkbox" id="useExisting"></td></tr>
 <tr><td>Account</td><td><select id="acc"><option>--Select--</option><option>QA-ACC-1</option></select></td></tr></table>
 <button type="submit" id="save">Save</button> <a href="/other">Other screen</a> <a href="http://example.org/">Leave</a>
</form><div class="error">Amount is required</div>`;

const server = http.createServer((req, res) => {
  if (req.method !== 'GET') writes.push(`${req.method} ${req.url}`);
  res.setHeader('Content-Type', 'text/html');
  if (req.url === '/login' && req.method === 'POST') { res.statusCode = 302; res.setHeader('Location', '/screen'); return res.end(); }
  if (req.url.startsWith('/screen')) return res.end(SCREEN);
  if (req.url.startsWith('/other')) return res.end('<h2>Other</h2>');
  return res.end(LOGIN);
});

await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;
const walksDir = path.join(ROOT, 'projects', PROJECT, 'observation', 'walks');
fs.mkdirSync(walksDir, { recursive: true });
fs.writeFileSync(path.join(walksDir, 'guard.walk.json'), JSON.stringify({
  name: 'guard', login: true,
  steps: [
    { do: 'capture', label: 'after login' },
    { do: 'check', selector: '#useExisting' },
    { do: 'select', selector: '#acc', option: 'QA-ACC-1' },
    { do: 'fill', selector: '#amt', value: '100' },
    { do: 'press', key: 'Enter' },                 // would submit the form → write-block must abort it
    { do: 'capture', label: 'filled' },
    { do: 'click', text: 'Save', exact: true },    // action word → must be refused, walk stops
    { do: 'click', text: 'Other screen' },         // never reached
  ],
}));

const env = { APP_URL: base, APP_USER: 'qa-user', APP_PASSWORD: 'qa-pass', APP_ENV_NAME: 'selftest', OBSERVE_BLOCK_WRITES: 'true' };
let ok = true;
const check = (cond, msg) => { console.log(`${cond ? 'PASS' : 'FAIL'}  ${msg}`); ok = ok && cond; };
try {
  const r = await run({ project: PROJECT, walkName: 'guard', env });
  globalThis.__r = r;
  check(writes.length === 1 && writes[0] === 'POST /login', `only the login POST reached the server (got: ${writes.join(', ') || 'none'})`);
  check(r.blocked.some((b) => b.why.startsWith('write blocked')), 'the form submit by Enter was blocked');
  check(/REFUSED click on "Save"/.test(r.stopped || ''), 'click on Save was refused and the walk stopped');
  check(!r.steps.some((s) => s.text === 'Other screen'), 'no step ran after the refusal');
  const f = r.captures[0]?.frames?.[0];
  check(!!f && f.fields.some((x) => x.label === 'Amount' && x.maxlength === 18 && x.required), 'inventory read label, maxlength and required');
  check(!!f && f.messages.includes('Amount is required'), 'inventory read the on-screen message');
  check(!JSON.stringify(r).includes(base), 'the result never contains the application URL');
} finally {
  server.close();
  fs.rmSync(path.join(ROOT, 'projects', PROJECT), { recursive: true, force: true });
}
if (!ok) console.log(JSON.stringify({ steps: globalThis.__r?.steps, stopped: globalThis.__r?.stopped }, null, 1));
console.log(ok ? '\nSELFTEST PASS' : '\nSELFTEST FAIL');
process.exit(ok ? 0 : 1);
