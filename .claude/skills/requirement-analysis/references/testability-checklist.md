# Testability checklist — one pass per REQ / BR

A statement is **Testable** when a tester can say, before running it, exactly
what input to give and exactly what they will see. Otherwise it is **Partly**
(some of it is checkable) or **Not testable** (nothing is), and needs a `Q-`.

| # | Check | Smell | Typical question |
|---|---|---|---|
| 1 | **Observable outcome** | "handle", "support", "manage", "maintain consistently", "ensure" | What will the user see / what will be stored? |
| 2 | **Exact message** | "display an error", "show a warning" with no text | What is the exact message text (and code)? |
| 3 | **Limits** | amount, length, count, date with no min/max/format | Min, max, decimals, currency, format? |
| 4 | **Equality edges** | "greater than", "at least", "within" | Is equal allowed? Which side wins at the boundary? |
| 5 | **Trigger and timing** | "when entered", "at authorization", "automatically" | Which action triggers it — field exit, save, authorise? |
| 6 | **Who** | passive voice: "is created", "is validated" | Which role does it, which role can see / override it? |
| 7 | **States** | create, link, block, close with no lifecycle | What states exist, which moves are allowed, what about reversal / rejection? |
| 8 | **Where** | "related paths", "specified fast paths", "relevant transaction" | Exactly which screens / transactions? |
| 9 | **Data source** | "retrieve", "load", "associated" | Loaded from where — which record, which field? |
| 10 | **Negative behaviour** | only the happy path is described | What happens when it fails / is not met? |
| 11 | **Vague words** | fast, user-friendly, appropriate, etc., and/or, if needed, as applicable | Replace with a measurable statement |
| 12 | **Self-declared gaps** | "not specified", "requires confirmation", "TBD" | Already a gap — raise it as-is |
| 13 | **Pictures** | the "after" screen is not shown / is the same as "before" | Please send the real new screen |
| 14 | **Contradiction** | two places say different things | Which one is right? (quote both) |
