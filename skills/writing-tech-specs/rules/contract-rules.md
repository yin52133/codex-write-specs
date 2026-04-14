# Contract Rules

Apply this file when the document introduces or changes a runtime entry point, interface, schema, state machine, or storage behavior.

Do not force this section into a workflow, rollout, migration, or cutover plan that only sequences existing operations.
If the plan depends on an existing contract without changing it, name the canonical contract and point to it instead of rewriting it.

## Minimum Required Contracts

Every implemented system, or every plan that changes system behavior, must define:

- one runtime entry contract (CLI or API)
- one persistent storage contract (schema)
- one source of truth declaration
- one deletion semantics declaration

If implementation or migration would stall on a missing field, missing return value, or missing error behavior, the contract is incomplete.

## Data Object Format

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `item_key` | string | yes | format: `scope.category.name` |
| `status` | enum | yes | `stable / candidate / disputed / rejected / quarantined` |
| `content_hash` | string | yes | SHA-256, detects manual edits |

Every enum field must list all valid values.
Every field with a format constraint must state it.

## CLI Command Format

```
memfold write-evidence
  --session-id  string   required
  --source-kind enum     required: user/tool/code/test/decision/feedback
  --summary     string   required, must not contain tokens/keys/cookies
  --promotable  0|1      required

success → { "evidence_id": "ev_...", "stored": true }
error 30 → SANITIZE_FAILED: summary contains sensitive content
error 31 → SESSION_NOT_FOUND
error 32 → JSONL_WRITE_FAILED
```

Rules:
- Every error code must have a name, not just a number
- Every return value must be fully defined — "returns success" is not a contract
- Optional parameters must be marked optional

## State Machine Format

When a field has defined transitions, write the state machine explicitly.

```
status transitions:

candidate ──► stable       (dreaming promotes)
candidate ──► rejected     (user feedback or dreaming discards)
stable    ──► disputed     (conflicting evidence found)
disputed  ──► quarantined  (dreaming isolates)
any       ──► rejected     (user explicitly rejects)
```

Do not list status values without showing what triggers each transition and who is responsible.

## Deletion Semantics

Every storage spec must declare which deletion model applies to each data type.

| Model | Behavior | Use when |
|-------|----------|----------|
| Hard delete | row or file removed | ephemeral data, sterile cleanup |
| Soft delete | `deleted_at` set, row stays | anything auditable |
| Redact | sensitive field → `[REDACTED]`, row stays | append-only logs with PII |

If the spec does not declare a deletion model, implementers will choose randomly.

## Cross-Storage Write Order

When a write touches multiple storage layers, the order must be explicit.

```
1. write SQLite mutation record (status=pending)
2. write to content layer (temp file → atomic replace)
3. update SQLite (status=applied_to_content)
4. recompile derived layers (boot/bundle.md, qmd/)
5. update SQLite (status=fully_applied)
```

A spec that says "write to SQLite and filesystem" without specifying order is incomplete.
