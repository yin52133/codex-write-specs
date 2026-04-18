# Diagram Rules

## When to Draw

ASCII diagrams are required when flow or structure matters.

Use ASCII for:
- startup or initialization sequence
- call order between modules or services
- layer ordering
- state transitions
- cross-system write order
- migration or rollout branching

## When Not to Draw

Do not use a diagram for:
- listing what a module does
- defining field-level contracts
- explaining a concept that is clearer as prose or a table

A diagram that is just labeled boxes with no directional information shows nothing.

## Diagram Types

Pick the type that matches the structure you are describing.

| Type | Use when | Example subjects |
|------|----------|-----------------|
| Sequence / call order | Modules call each other in a defined order | startup load, request handling, write pipeline |
| State machine | An object or field has defined transitions with triggers | job lifecycle, document status, deployment state |
| Layer diagram | Components stack vertically with clear dependency direction | storage layers, processing pipeline |
| Dependency graph | A module depends on others; arrows point to dependencies | package deps, module coupling |
| Data flow | Data transforms as it moves through the system | input → parse → validate → store |

If two types fit, prefer sequence or state machine. They force explicit order and triggers.

## Precision Level

Scale detail to the question being answered.

**Overview diagram**: show main components and direction only. Omit internal steps and error branches. Use when the reader needs orientation.

```
client ──► API ──► queue ──► worker ──► store
```

**Full diagram**: show every branch, label arrows, and show failure paths. Use for runtime flows that implementers will follow directly.

```
client request
      │
      ▼
POST /jobs
      │
      ├── validation fails? ──► 400 INVALID_REQUEST
      │
      ▼
persist job record
      │
      ├── database write fails? ──► 503 STORAGE_UNAVAILABLE
      │
      ▼
enqueue worker task
      │
      ├── queue publish fails? ──► mark job=queued_failed; return 503
      │
      ▼
returns { job_id, status: "queued" }
```

If you draw a full diagram, the failure branch is required. If there is no meaningful failure branch, say so explicitly.

## Requirements

Every diagram must:
- show direction with arrows (`──►`)
- show order top-to-bottom or left-to-right
- use names a human can read immediately
- show the failure branch if behavior differs from success

## Mermaid

Default is ASCII. Use Mermaid only when the user explicitly requests it.

When switching to Mermaid, choose the matching type:

| Mermaid type | Use for |
|-------------|---------|
| `flowchart TD` or `flowchart LR` | call order, data flow, layer diagrams |
| `sequenceDiagram` | multi-party call sequences with messages |
| `stateDiagram-v2` | state machines with named transitions |
| `graph TD` | dependency graphs |

Mermaid example (sequence):

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Queue

    Client->>API: POST /jobs
    API->>Queue: publish(job_id)
    Queue-->>API: ack or QUEUE_UNAVAILABLE
    API-->>Client: { job_id, status }
```

Mermaid example (state machine):

```mermaid
stateDiagram-v2
    [*] --> queued
    queued --> running: worker claims job
    running --> succeeded: work completes
    running --> failed: terminal error
    running --> queued: lease expires and retry is scheduled
    queued --> cancelled: operator cancels before claim
```
