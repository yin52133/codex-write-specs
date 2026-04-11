# Diagram Rules

## When to Draw

ASCII diagrams are required when flow or structure matters.

Use ASCII for:
- startup sequence
- call order between modules
- layer ordering
- state transitions
- cross-system write order

## When Not to Draw

Do not use a diagram for:
- listing what a module does (use a table)
- explaining a concept (use prose)
- decorating a section that would be clearer as a list

A diagram that is just labeled boxes with no arrows shows nothing.

## Diagram Types

Pick the type that matches the structure you're describing.

| Type | Use when | Example subjects |
|------|----------|-----------------|
| Sequence / call order | Modules call each other in a defined order | startup load, request handling, write pipeline |
| State machine | A field or object has defined transitions with triggers | status field, session lifecycle, job states |
| Layer diagram | Components stack vertically with clear dependency direction | storage layers, processing pipeline |
| Dependency graph | A module depends on others; arrows point to dependencies | package deps, module coupling |
| Data flow | Data transforms as it moves through the system | input → parse → validate → store |

Use the type that makes order and direction visible. If two types fit, prefer sequence or state machine — they force explicit triggers and owners.

## Precision Level

Scale detail to the question being answered.

**Overview diagram**: show main components and direction only. Omit internal steps and error branches. Use when the reader needs orientation, not implementation guidance.

```
client ──► API ──► store ──► disk
```

**Full diagram**: show every branch, label every arrow, show failure paths. Use for runtime flows that implementers will follow directly. This is the default for all contract-level specs.

```
session start
      │
      ▼
memfold load --mode normal --intent startup
      │
      ├── reads boot/bundle.md
      │         │
      │         └── file missing? → return degraded=true, items=[]
      │
      ▼
returns { items: [...], total_tokens: 128, degraded: false }
      │
      ▼
host injects items[].text into system prompt
```

If you draw a full diagram, the failure branch is required. If you omit the failure branch, it must be noted explicitly ("no error path: operation is always synchronous and local").

## Requirements

Every diagram must:
- show call direction with arrows (`──►`)
- show order top-to-bottom or left-to-right
- label each arrow or box with a name a human can read immediately
- show the failure branch if behavior differs from the success path

## Mermaid

Default is ASCII. Use Mermaid only when the user explicitly requests it.

When switching to Mermaid, choose the diagram type that matches:

| Mermaid type | Use for |
|-------------|---------|
| `flowchart TD` or `flowchart LR` | call order, data flow, layer diagrams |
| `sequenceDiagram` | multi-party call sequences with messages |
| `stateDiagram-v2` | state machines with named transitions |
| `graph TD` | dependency graphs |

Mermaid example (sequence):

```mermaid
sequenceDiagram
    participant Host
    participant Memfold
    participant Disk

    Host->>Memfold: load --mode normal
    Memfold->>Disk: read boot/bundle.md
    Disk-->>Memfold: content or ENOENT
    Memfold-->>Host: { items, degraded }
```

Mermaid example (state machine):

```mermaid
stateDiagram-v2
    [*] --> candidate
    candidate --> stable: dreaming promotes
    candidate --> rejected: feedback or dreaming discards
    stable --> disputed: conflicting evidence
    disputed --> quarantined: dreaming isolates
    stable --> rejected: user explicitly rejects
```

Apply the same precision rules to Mermaid as to ASCII: show failure branches in full diagrams, use overview form when orientation is the goal.
