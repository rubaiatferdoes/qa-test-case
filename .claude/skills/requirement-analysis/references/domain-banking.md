# Domain pack — banking, trade finance, payments

Add to the generic checklist when the document is about a core-banking,
trade-finance, treasury or payment system. Each row is a **question to
ask**, never an assumed answer.

## Accounts
- [ ] Account status: active, dormant, inactive, blocked / frozen, closed, under lien — what does each do to this change?
- [ ] Account type / product: which products count (e.g. "DAD account" = which product codes?)
- [ ] Currency of the account vs currency of the transaction; FCY / LCY conversion, rate type
- [ ] Customer ownership: may account X be used for customer Y's transaction?
- [ ] Branch ownership: may branch A's user use branch B's account?
- [ ] Balance: is available balance checked? Overdraft / lien / hold?

## Amounts
- [ ] Decimal places per currency, rounding rule, max amount, zero, negative
- [ ] Equal-to-limit cases (≥ vs >), tolerance, partial amounts, multiple partial realisations
- [ ] Which amount is compared — entered, converted, net of charges?

## Transaction lifecycle
- [ ] Maker → checker (authorise / reject / return); what the checker sees of the new data
- [ ] Created-at-authorisation records: what if authorisation is rejected — is anything created?
- [ ] Reversal / cancellation / amendment of the transaction and its effect on linked records
- [ ] Back-value / value date, holidays, end-of-day cut-off

## Trade finance specifics
- [ ] LC / contract / bill linkage: one export LC → many BTB LCs? amendments to the LC?
- [ ] Entitlement / margin calculation is out of scope? Then only its *use* is tested
- [ ] Bill realisation: partial realisation, over-realisation, realisation in another currency
- [ ] Which fast paths read the linkage (consistency across screens)

## Control and audit
- [ ] Audit trail fields, who can view it, retention
- [ ] Override rights (can a supervisor bypass a block?) and whether overrides are audited
- [ ] Regulatory or MIS reports that read the changed data (even if "reporting is out of scope", regression)
