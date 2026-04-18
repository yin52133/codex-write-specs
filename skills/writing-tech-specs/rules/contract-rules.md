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
