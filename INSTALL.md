# Install Codex Write Specs

Use the Codex plugin marketplace command. Do not clone this repository into `~/plugins`, and do not edit marketplace JSON by hand.

## Install

```bash
codex plugin marketplace add yin52133/codex-write-specs --ref main
```

This command installs the marketplace declared in `.agents/plugins/marketplace.json`. The marketplace exposes the plugin package at `plugins/codex-write-specs/`, whose `.codex-plugin/plugin.json` loads the `writing-tech-specs` skill from `plugins/codex-write-specs/skills/writing-tech-specs/` and commands from `plugins/codex-write-specs/commands/`.

After adding the marketplace, install or enable `codex-write-specs` from Codex's plugin UI. The marketplace policy is `AVAILABLE`, so adding the marketplace makes the plugin available; installing it enables the plugin and materializes the plugin cache under `~/.codex/plugins/cache/...`.

On Codex CLI builds that do not expose a `codex plugin install` subcommand, this second step is still required; it is performed by the Codex plugin UI through the app-server `plugin/install` API. Do not copy files into `~/.codex/plugins/cache` as the installation method.

Headless local verification should show this skill in a new prompt input:

```text
codex-write-specs:writing-tech-specs
```

In Codex chat, invoke the skill explicitly with `$`:

```text
$codex-write-specs:writing-tech-specs write an HTML implementation spec for this feature
```

The plugin ships two slash command entries. `/writing-tech-specs` is the primary command; `/codex-write-specs` is a discoverable plugin-name alias.

```text
/writing-tech-specs
/codex-write-specs
```

## Upgrade

```bash
codex plugin marketplace upgrade yin52133-codex-write-specs
```

## Remove

```bash
codex plugin marketplace remove yin52133-codex-write-specs
```

This removes the marketplace registration. If the plugin was enabled in config, disable or uninstall `codex-write-specs` from Codex's plugin UI first. Uninstalling removes the installed plugin cache; removing the marketplace only removes the source registration.

## Remove Older Broken Marketplace Name

Older releases used `codex-write-specs` as both the marketplace name and plugin name. If uninstalling the plugin made it disappear from the plugin list, remove the old marketplace registration and add the current one:

```bash
codex plugin marketplace remove codex-write-specs
codex plugin marketplace add yin52133/codex-write-specs --ref main
```

The current marketplace name is `yin52133-codex-write-specs`; the plugin name remains `codex-write-specs`.

## Local Development Install

Use the local repository path only while developing this plugin:

```bash
codex plugin marketplace add /home/ps/project/codex-write-specs
```

For published usage, prefer the GitHub command with `--ref main`.

## Verify

Start a new Codex session after install. The plugin should expose the `$codex-write-specs:writing-tech-specs` skill and show `/writing-tech-specs` plus `/codex-write-specs` in slash command discovery.

Headless verification should show the installed cache version in prompt input:

```text
codex-write-specs:writing-tech-specs
.../plugins/cache/yin52133-codex-write-specs/codex-write-specs/0.2.1/...
```

Generated design packages should default to:

```text
design/
├── index.html
├── modules/
│   └── ...
└── checklist.json
```

Markdown output is legacy fallback only.
