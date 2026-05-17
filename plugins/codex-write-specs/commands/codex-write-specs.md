# /codex-write-specs

Open the Codex Write Specs command surface for writing or revising detailed, HTML-first technical specs.

## Arguments

- `task`: required. The design or planning task to perform.
- `mode`: optional. Common values: `implementation-spec`, `migration-plan`, `rollout-plan`, `cutover-plan`, `architecture-spec`, `contract`, `update-existing-spec`.
- `output`: optional. Default: `html`. Use `markdown` only for legacy fallback.

## Workflow

1. Use the `$codex-write-specs:writing-tech-specs` skill.
2. Produce or update an HTML-first design package by default.
3. Prefer `design/index.html`, linked `design/modules/*.html`, and `design/checklist.json` for new packages.
4. Configure Mermaid in the HTML so diagrams render directly.
5. Use Markdown only as a legacy fallback when the repository or reviewer requires it.

## Examples

```text
/codex-write-specs write an HTML implementation spec for a retry-safe job processor
/codex-write-specs update the storage spec for the new ownership model
```
