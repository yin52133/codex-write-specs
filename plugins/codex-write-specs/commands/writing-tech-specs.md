# /writing-tech-specs

Write or revise an HTML-first technical design package, implementation plan, migration plan, rollout plan, RFC, architecture spec, interface contract, schema, state machine, or implementation spec.

## Arguments

- `task`: required. The design or planning task to perform.
- `mode`: optional. Common values: `implementation-spec`, `migration-plan`, `rollout-plan`, `cutover-plan`, `architecture-spec`, `contract`, `update-existing-spec`.
- `output`: optional. Default: `html`. Use `markdown` only for legacy fallback.

## Workflow

1. Use the `$codex-write-specs:writing-tech-specs` skill.
2. Prefer the repository's existing canonical docs when updating an existing design.
3. For new design packages, default to:

```text
design/
├── index.html
├── modules/
│   └── ...
└── checklist.json
```

4. Put detailed submodule design in linked `modules/*.html` files.
5. Use Mermaid diagrams in HTML for architecture, flow, state, class, ER, rollout, or dependency views when the diagram removes ambiguity.
6. Keep execution tracking in `checklist.json` when tracking is part of the deliverable.
7. Each implementation phase must include a goal, scoped changes, verification signal, and blocking dependency when relevant.

## Examples

```text
/writing-tech-specs write an HTML implementation spec for a retry-safe job processor
/writing-tech-specs write a migration plan from polling to event-driven processing with checklist.json
/writing-tech-specs update the existing storage spec for the new ownership model
```
