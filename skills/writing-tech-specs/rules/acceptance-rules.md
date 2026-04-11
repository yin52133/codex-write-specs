# Acceptance Rules

## Format

Every critical capability must have all three:

```
Capability: startup loading is deterministic
  Failure example: same snapshot returns different items on second load
  Expected: same mode + scope + intent always returns same item set and order
  Completion signal: two consecutive load calls produce byte-identical item lists

Capability: rejected claims cannot re-enter long-term memory
  Failure example: tombstoned claim reappears in stable/ after dreaming
  Expected: claim_fingerprint match blocks promotion regardless of summary rewording
  Completion signal: tombstone bypass rate = 0 across all test cases
```

## Zero-Tolerance Thresholds

Safety-critical behaviors must be written as exact zeros, not percentages.

```
tombstone bypass rate:           0
sensitive content in any layer:  0
analysis draft promotion rate:   0
sterile-origin promotion rate:   0
```

Zero-tolerance thresholds are categorically different from performance budgets.
Do not write "< 1%" or "near zero" for behaviors that must never happen.

## What to Avoid

Do not write:
- "works correctly"
- "should be stable"
- "fast enough"
- "performs well under load"

Every acceptance criterion must be checkable without reading the source code.

## Completion Signal Rules

A completion signal must be observable behavior, not an implementation state.

Bad: "the code is written and reviewed"
Bad: "the module is complete"
Good: "memfold init runs cleanly and creates all expected directories"
Good: "two consecutive load calls under the same snapshot return byte-identical results"
