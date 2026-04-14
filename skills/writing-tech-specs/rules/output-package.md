# Output Package

Default to a doc set, not one giant file.

## Required Files

- `spec.md` — main document: problem, scope, flows, contracts, acceptance, phases
- `changes.md` — revision log only
- `references.md` — references and design decision mappings only

For plan-first work, keep one canonical `spec.md` unless a separate file is genuinely needed for audience or size.
Do not create both `plan.md` and `spec.md` if they restate the same content.

## Optional Contract Files

Add these when a section in `spec.md` exceeds one screen:

- `cli-contract.md`
- `api-contract.md`
- `schema.md`
- `filesystem-layout.md`
- `state-machine.md`
- `host-integration.md`

**Split trigger:** if one section requires scrolling to read, it belongs in its own file.

For migration, rollout, or workflow-heavy documents, split by topic inside the same canonical doc set.

Good:
- `04-cutover.md`
- `05-validation.md`

Bad:
- `spec.md` plus `migration-plan.md` that repeats the same plan
- `spec.md` plus `workflow.md` that mirrors the same execution steps

## Numbered Files for Large Systems

For systems with many independent subsystems, number by topic:

- `01-overview.md`
- `02-loading.md`
- `03-storage.md`
- ...

## What Not to Do

Do not stuff everything into one monolithic document.
Do not create a file per decision — group by topic.
