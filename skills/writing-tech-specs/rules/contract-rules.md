# Contract Rules

Apply this file when the document introduces or changes a runtime entry point, interface, schema, state machine, or storage behavior.

Do not force this section into a workflow, rollout, migration, or cutover plan that only sequences existing operations.
If the plan depends on an existing contract without changing it, name the canonical contract and point to it instead of rewriting it.

## Minimum Required Contracts

Every implemented system, or every plan that changes system behavior, should define the contracts that remove ambiguity for the implementer.

Typical minimum set:
- one runtime entry contract (CLI, API, worker entry, or event)
- one persistent data contract when state changes are involved
- one ownership or source-of-truth declaration when multiple layers interact
- one deletion or retention declaration when data can be removed, hidden, or redacted

If implementation would stall on a missing field, missing return value, missing error behavior, or missing ownership rule, the contract is incomplete.

## Data Object Format

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `job_id` | string | yes | stable identifier |
| `status` | enum | yes | `queued / running / succeeded / failed / cancelled` |
| `updated_at` | timestamp | yes | RFC 3339 |

Every enum field must list all valid values.
Every field with a format constraint must state it.

## Runtime Entry Format

Use a compact, checkable format.

```
POST /jobs
  body.request_key   string   required
  body.payload       object   required
  body.priority      enum     optional: low/normal/high

success → { "job_id": "job_...", "status": "queued" }
error 400 → INVALID_REQUEST
error 409 → IDEMPOTENCY_CONFLICT
error 503 → QUEUE_UNAVAILABLE
```

Rules:
- every error code or error name must be defined
- every return value must be concrete
- optional parameters must be marked optional

## Failure Semantics

Default to explicit failure for:
- invalid input
- missing required dependencies or files
- broken preconditions
- contract violations
- impossible or corrupted state

Do not quietly convert these cases into success, empty output, or silent skip.

Bad:
- "if the config file is missing, continue with defaults and return success"
- "if one required shard is missing, skip it and finish normally"

Good:
- "missing config aborts with `CONFIG_MISSING`"
- "missing required shard marks the run failed and emits `SHARD_MISSING`"

If the system really does support retry, degradation, skip, best-effort, or partial success, the contract must define all of the following:
- the trigger for entering that mode
- whether the final status is success, partial success, or failure
- what work was intentionally not performed
- what signal reaches the user or operator
- what invariants still hold

If those fields are missing, the fallback semantics are underspecified and should not be treated as a valid design.

## State Machine Format

When an object has defined transitions, write the state machine explicitly.

```
job status transitions:

queued   ──► running    (worker claims job)
running  ──► succeeded  (work completes)
running  ──► failed     (terminal error)
running  ──► queued     (lease expires and retry is scheduled)
queued   ──► cancelled  (operator cancels before claim)
```

Do not list state values without showing what triggers each transition and who is responsible.

## Deletion and Retention Semantics

Every storage spec must declare which model applies to each data type.

| Model | Behavior | Use when |
|-------|----------|----------|
| Hard delete | row or file removed | ephemeral data, disposable artifacts |
| Soft delete | delete marker or `deleted_at` set | auditable business records |
| Redact | sensitive fields overwritten or blanked | append-only logs with regulated content |
| Suppression marker | record persists only to block re-creation or replay | idempotency, suppression, dedupe |

If the spec does not declare a deletion or retention model, implementers will choose inconsistently.

## Cross-System Write Order

When one action touches multiple systems, the order must be explicit.

```
1. persist intent or owning record in the primary system
2. write primary content or side effect
3. update status to reflect the applied write
4. refresh derived systems or indexes
5. emit completion event or success response
```

A spec that says "write to the database and storage" without specifying order is incomplete.
