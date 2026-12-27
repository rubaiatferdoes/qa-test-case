---
description: 'Step 3 — Test Case Writer agent — manual test cases (UI, and API when the document describes one), one expected result per case, module indexes and the RTM'
argument-hint: '[project:<slug>] [module:<slug> | SC-… | P0] [allow-draft] [feedback…]'
---

Launch the `test-case-writer` agent for: $ARGUMENTS

The plan and coverage matrix must be approved unless `allow-draft`.
Afterwards run `python scripts/check_test_cases.py <project>` and
`python scripts/check_traceability.py <project> --write`, and show both summaries.

End with "Next: `/srs:review`."
