# Mermaid UML Rules

Use Mermaid diagrams in HTML design documents when a visual representation removes ambiguity about order, ownership, state, relationships, or deployment shape.

Do not include a diagram just to decorate the document. Every diagram must answer a concrete design question that prose or a table would answer less clearly.

## Diagram Selection

| Mermaid diagram | Use when | Good subjects |
|-----------------|----------|---------------|
| `flowchart TD` / `flowchart LR` | The reader needs control flow, data flow, dependency direction, or layer order | processing pipeline, validation branch, module dependency map, cross-system write order |
| `sequenceDiagram` | Multiple actors call each other in time order | request handling, startup initialization, async handoff, API-to-worker workflow |
| `stateDiagram-v2` | A stateful object has allowed transitions and triggers | job lifecycle, document status, deployment state, retry lease ownership |
| `classDiagram` | Type structure, fields, methods, or inheritance/composition relationships matter | domain model, service interface, adapter contract, plugin component shape |
| `erDiagram` | Persistent entities and cardinality matter | relational schema, event ledger, idempotency table, ownership records |
| `C4Context` / `C4Container` | System context or container boundaries matter and the renderer supports Mermaid C4 | external system boundary, service container overview, deployment ownership map |
| `journey` | Human or operator workflow is the primary risk | manual cutover, incident response, approval workflow |
| `gantt` | Time, sequencing, and parallel rollout windows matter | migration schedule, staged rollout, cutover timeline |
| `mindmap` | The task is early decomposition and no execution order exists yet | option grouping, feature taxonomy, module inventory |

If two types fit, prefer the one that exposes the implementation risk:
- use `sequenceDiagram` for call order
- use `stateDiagram-v2` for lifecycle correctness
- use `erDiagram` for storage ownership and cardinality
- use `flowchart` for branching or data movement

## Required Detail

Every Mermaid diagram must:
- use human-readable node and participant names
- label non-obvious arrows
- show failure branches when behavior differs from success
- include the owner or actor when ownership matters
- use stable IDs or labels that match nearby section names where practical

Do not duplicate the same flow in both prose and Mermaid unless each form carries different information. Put the rule or decision in prose, then let the diagram show order, branching, cardinality, or state transitions.

## HTML Embedding Pattern

Use `<pre class="mermaid">` in HTML:

```html
<pre class="mermaid">
sequenceDiagram
    participant Client
    participant API
    participant Queue

    Client->>API: POST /jobs
    API->>Queue: publish(job_id)
    Queue-->>API: ack or QUEUE_UNAVAILABLE
    API-->>Client: { job_id, status }
</pre>
```

Keep Mermaid source readable in code review. Do not minify diagram text or generate unreadable one-line diagrams.

## Examples

### State Machine

```mermaid
stateDiagram-v2
    [*] --> queued
    queued --> running: worker claims job
    running --> succeeded: work completes
    running --> failed: terminal error
    running --> queued: lease expires
    queued --> cancelled: operator cancels before claim
```

### Entity Relationship

```mermaid
erDiagram
    JOB ||--o{ JOB_ATTEMPT : has
    JOB {
        string job_id
        string status
        datetime updated_at
    }
    JOB_ATTEMPT {
        string attempt_id
        string job_id
        string owner_id
    }
```

### Class Structure

```mermaid
classDiagram
    class RetryPolicy {
        +int max_attempts
        +duration lease_timeout
        +shouldRetry(error) bool
    }
    class JobRunner {
        +claim(job_id)
        +complete(job_id)
        +fail(job_id, error)
    }
    JobRunner --> RetryPolicy : applies
```
