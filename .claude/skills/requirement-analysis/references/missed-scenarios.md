# Missed-scenario checklist (domain-neutral)

What an experienced tester asks about ANY change. Use only the rows that
matter for the change in hand; a row the document settles is not a gap.

## Inputs and validation (never skip — every field)
- [ ] Every field in the field inventory walked through
      [field-validation-checklist.md](../../test-strategy/references/field-validation-checklist.md)
      by its kind (amount, text, account, list, option, dependent, auto-loaded, date, currency)
- [ ] Required vs optional for every field the change adds or makes conditional
- [ ] Min / max / boundary (equal to the limit), decimals, negative, zero
- [ ] Format, allowed characters, currency, date range
- [ ] Cross-field: must differ, must match, compared, against a balance, changed after a dependent value was set
- [ ] What happens on invalid input — message text, field highlighted, can the user correct and continue?
- [ ] Client-side vs server-side check (does the rule also hold when the screen is bypassed — API, import, batch?)

## Flow and state
- [ ] Every new option / toggle: what happens if the user switches it back and forth before saving
- [ ] Save as draft, cancel, back button, session timeout mid-flow
- [ ] Maker–checker: what does the authoriser see; reject / return / re-submit; same user cannot authorise
- [ ] Edit after save, edit after authorisation, delete / reversal / cancellation of the transaction
- [ ] Records created automatically: when exactly, with which values, what if creation fails

## Data and links
- [ ] A linked record that is later closed, blocked, frozen, dormant or deleted
- [ ] One record linked to many / many to one — allowed?
- [ ] Existing data created before the change (migration, old transactions without the new field)
- [ ] Consistency of the same data shown on several screens

## Permissions and security (never skip)
- [ ] Walk [security-checklist.md](../../test-strategy/references/security-checklist.md) S1–S12
- [ ] Which roles see and use the new control; a role without the right
- [ ] Branch / unit / customer scope — can a user pick another branch's or customer's record?
- [ ] Server-side: does a blocked value still get rejected when the request is edited?
- [ ] Audit: who, when, what, before/after values; can audit records be edited?
- [ ] Error messages do not leak internals (stack trace, SQL)

## Negative (never skip)
- [ ] Each block / limit rule: every way to break it, not only the obvious one
- [ ] Wrong record: wrong type, wrong status, wrong customer, does not exist
- [ ] Wrong order: act before the prerequisite step, after cancel / reject / amend
- [ ] Double submit, back button after save, reload mid-entry

## Integration and regression
- [ ] Screens named as "existing, impacted": what must NOT change (regression)
- [ ] Reports, statements, notifications, interfaces that read the changed data
- [ ] End-of-day / batch jobs that read or post it
- [ ] Concurrency: two users on the same record at once

## Non-functional (only when the document raises it)
- [ ] Response time, volume, browser support, accessibility
