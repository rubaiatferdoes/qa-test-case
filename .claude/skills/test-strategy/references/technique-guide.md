# Test design techniques — a junior's guide

| Technique | Use it when | How | Example |
|---|---|---|---|
| **Equivalence partitioning** | A field accepts groups of values that behave the same | Pick one value from each group (valid and each invalid group) | Account: a DAD account / a non-DAD account / no account |
| **Boundary value analysis** | There is a limit or a comparison | Test just below, exactly at, and just above the limit | Credit ≥ entitlement 1,000.00 → 999.99 / 1,000.00 / 1,000.01 |
| **Decision table** | The result depends on several conditions together | One column per meaningful combination | BTB amount entered? × DAD option chosen? → can proceed? |
| **State transition** | A record moves through states | Each allowed move, each forbidden move | Entered → Authorised → (create DAD); Entered → Rejected → (no DAD) |
| **Role matrix** | Rights differ by role | Allowed role does it; other role cannot; maker ≠ checker | Maker enters, authoriser approves, maker cannot approve own |
| **Error guessing** | Experience says it breaks | Double submit, back button, session timeout, toggling an option twice | Tick "use existing", choose account, untick, save |
| **Consistency check** | The same data shows in several places | Change it once, check every place | DAD linked in FP-4101 shows in FP-4108 and FP-4068 |
| **Regression** | An existing screen is touched | What worked before must still work | FP-4101 without BTB amount saves as before |
| **Field validation** | Any field the change adds or changes | Walk the classes of its kind in [field-validation-checklist.md](field-validation-checklist.md) — one data row per class | Transfer amount: empty / 0 / −1 / abc / 10.123 / 0.01 / very large / `' " < >` |
| **Negative testing** | Any rule that blocks something | Break it every distinct way, one row or scenario per way | Payment source: non-DAD / DAD of another transaction / closed DAD / another customer's DAD |
| **Functional security** | Every new or changed screen and action | Walk [security-checklist.md](security-checklist.md): wrong role, maker = checker, other customer's data, edited request, special characters, logout | Edit the request to send a non-DAD destination — the server must refuse |

**Boundary tip:** "equal to or greater than" means *equal is allowed* — the
equal row is the one most often broken. For money, step by the smallest unit
of the currency (0.01), and ask how many decimals the currency has.
