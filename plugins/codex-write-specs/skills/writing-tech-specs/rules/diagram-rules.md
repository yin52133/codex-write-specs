# Diagram Rules

## When to Draw

Diagrams are required when flow or structure matters. In new HTML design packages, Mermaid is the default diagram format so the rendered document shows the actual design graph. In legacy Markdown fallback, ASCII remains acceptable when Mermaid rendering is unavailable.

Use diagrams for:
- startup or initialization sequence
- call order between modules or services
- system boundary or architecture overview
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
| System boundary / architecture | The reader needs to see caller, entrypoint, reads/writes, outputs, and untouched leaves | tool wrapper, batch pipeline, service boundary |
| Sequence / call order | Modules call each other in a defined order | startup load, request handling, write pipeline |
| State machine | An object or field has defined transitions with triggers | job lifecycle, document status, deployment state |
| Layer diagram | Components stack vertically with clear dependency direction | storage layers, processing pipeline |
| Dependency graph | A module depends on others; arrows point to dependencies | package deps, module coupling |
| Data flow | Data transforms as it moves through the system | input → parse → validate → store |

If two types fit, prefer sequence or state machine. They force explicit order and triggers.

For HTML output, choose Mermaid syntax using [mermaid-uml-rules.md](mermaid-uml-rules.md). For Markdown fallback, keep ASCII diagrams readable and directional.

## Reuse Before Redraw

Before drawing a new boundary or architecture diagram, check whether the repository already has a canonical diagram for the same structure.

Good:
- reuse the existing diagram when it is still correct
- update the existing canonical diagram in place when the boundary changed materially
- draw a new diagram only when the current document introduces a genuinely different structure or audience need

Bad:
- redrawing the same architecture in every rollout, cutover, tracker, or iteration note
- copying an older diagram and letting the copies drift
- replacing a still-correct canonical diagram just because a nearby paragraph changed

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

## Boundary / Architecture Diagram Pattern

Use a boundary or architecture diagram when the main question is "what touches what" rather than "what line executes next".
Draw or update one when the boundary is new, changed, ambiguous, or otherwise material to implementation.
If the boundary is already well covered by an existing canonical diagram and this revision does not change it, reference that diagram instead of redrawing it.

A good boundary diagram usually shows:
- the caller or operator
- the primary entrypoint
- config, datasets, or upstream systems that are read
- internal module families when they matter
- outputs, reports, or downstream systems that are written or served
- leaves that stay unchanged, either in the diagram or as a short list under it

Legacy Markdown fallback example:

```text
User / Scheduler
  └── calls ──► tools/example/main.py
                  ├── reads ──► config/*.json
                  ├── reads ──► source snapshot / raw files
                  ├── calls ──► src/*
                  ├── writes ──► output/<run_id>/
                  └── serves ──► dashboard/app.py

Leaves unchanged:
- core/
- signals/
- unrelated tools
```

Do not use the architecture diagram to hide the runtime flow.
If call order matters, add a separate runtime flow diagram.
Do not add a boundary diagram to a plan-only revision just because multiple systems happen to exist.

## Runtime Flow Pattern

For pipelines, wrappers, and batch tools, the most reusable pattern is:
- one main success-path flow
- one failure flow if behavior differs materially from success
- optional sub-flow for report generation, checkpointing, or other major branch

Do not force every error branch into the architecture diagram.
Keep boundary diagrams for structure and runtime diagrams for order.

## Requirements

Every diagram must:
- show direction with arrows (`──►`)
- show order top-to-bottom or left-to-right
- use names a human can read immediately
- show the failure branch if behavior differs from success

For Mermaid diagrams, arrow syntax depends on the Mermaid diagram type. Direction and order must still be visually clear.

## Mermaid

Default for new HTML design packages is Mermaid. Use ASCII only for legacy Markdown fallback or when the repository cannot render Mermaid.

When using Mermaid, choose the matching type:

| Mermaid type | Use for |
|-------------|---------|
| `flowchart TD` or `flowchart LR` | call order, data flow, layer diagrams |
| `sequenceDiagram` | multi-party call sequences with messages |
| `stateDiagram-v2` | state machines with named transitions |
| `graph TD` | dependency graphs |
| `classDiagram` | type, component, or interface structures |
| `erDiagram` | persistent entities and cardinality |
| `gantt` | rollout, migration, or cutover schedules |

See [mermaid-uml-rules.md](mermaid-uml-rules.md) for scenario-based selection guidance.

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
