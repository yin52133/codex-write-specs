# Output Package

Default to a doc set, not one giant file.

## Required Files

- `spec.md` — main document: problem, scope, flows, contracts, acceptance, phases
- `changes.md` — revision log only
- `references.md` — references and design decision mappings only

## Optional Contract Files

Add these when a section in `spec.md` exceeds one screen:

- `cli-contract.md`
- `api-contract.md`
- `schema.md`
- `filesystem-layout.md`
- `state-machine.md`
- `host-integration.md`

**Split trigger:** if one section requires scrolling to read, it belongs in its own file.

## Numbered Files for Large Systems

For systems with many independent subsystems, number by topic:

- `01-overview.md`
- `02-loading.md`
- `03-storage.md`
- ...

## What Not to Do

Do not stuff everything into one monolithic document.
Do not create a file per decision — group by topic.
