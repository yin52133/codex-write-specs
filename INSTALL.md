# Install Codex Write Specs

Use the Codex plugin marketplace command. Do not clone this repository into `~/plugins`, and do not edit marketplace JSON by hand.

## Install

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref main
```

This command installs the marketplace declared in `.agents/plugins/marketplace.json`. The marketplace exposes the root plugin declared in `.codex-plugin/plugin.json`, which loads the `writing-tech-specs` skill from `skills/writing-tech-specs/`.

## Upgrade

```bash
codex plugin marketplace upgrade codex-write-specs
```

## Remove

```bash
codex plugin marketplace remove codex-write-specs
```

## Local Development Install

Use the local repository path only while developing this plugin:

```bash
codex plugin marketplace add /home/ps/project/codex-write-specs
```

For published usage, prefer the GitHub command with `--ref main`.

## Verify

Start a new Codex session after install. The plugin should expose the `writing-tech-specs` skill and apply when writing implementation plans, technical specs, migration plans, rollout plans, interface contracts, state machines, or architecture docs.

Generated design packages should default to:

```text
design/
├── index.html
├── modules/
│   └── ...
└── checklist.json
```

Markdown output is legacy fallback only.
