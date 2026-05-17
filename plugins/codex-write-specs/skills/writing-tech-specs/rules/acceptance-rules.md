# Acceptance Rules

## Format

Every critical capability must have all three:

```
Capability: retry handoff is deterministic
  Failure example: the same timed-out job is reclaimed by two workers
  Expected: one reclaim path wins and the other observes the updated owner
  Completion signal: duplicate reclaim count = 0 in the reclaim test matrix

Capability: repeated create requests are idempotent
  Failure example: the same idempotency key creates two jobs
  Expected: the second request returns the original job_id and creates no new side effect
  Completion signal: duplicate create count = 0 across all idempotency tests
```

## Zero-Tolerance Thresholds

Safety-critical behaviors must be written as exact zeros, not percentages.

```
duplicate side-effect count:        0
unauthorized state transition:      0
hidden-deleted-record leak count:   0
contract mismatch in canary checks: 0
```

Zero-tolerance thresholds are categorically different from performance budgets.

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
Good: "replaying the same request key returns the original result and writes no second row"
Good: "a timed-out job is reclaimed once and only once across the recovery test matrix"

## Phase Verification

When acceptance criteria feed implementation phases, use a `Verify` line in the phase and point it to the observable signal.

Good:

```text
Phase 1: request idempotency
  Goal: repeated create requests produce one side effect
  Changes: request ledger, uniqueness check, duplicate response path
  Verify: replaying the same request key returns the original result and writes no second row
```

Bad:
- `Verify: implementation complete`
- `Verify: manually test the integration`
- `Verify: works end to end`
