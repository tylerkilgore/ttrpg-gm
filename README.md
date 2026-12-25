# ttrpg-gm

A Claude Code plugin for running tabletop RPG campaigns in an Obsidian vault, for any system.

| Skill | Use it to |
|---|---|
| `setup-obsidian` | install Obsidian, create or clone the vault, sync it through a private GitHub repo |
| `new-campaign` | start a campaign |
| `session-prep` | prep the next session |
| `session-recap` | turn raw notes into a session note and update what changed |
| `generate` | create NPCs, locations, encounters, items, factions |
| `process-inbox` | file quick-capture notes |
| `find-maps` | search your map library (needs MapVault, a separate tool that isn't public) |

## Install
```sh
claude plugin marketplace add tylerkilgore/ttrpg-gm
claude plugin install ttrpg-gm@ttrpg
```
Then ask Claude to "set up Obsidian for my campaign". To try a local copy for one session: `claude --plugin-dir <folder>`.

General workflow lives here. Anything specific to one campaign (canon, session names, stat format, its own tools) belongs
in that campaign's `CLAUDE.md`, which wins over the skills. Needs Python 3.9+. Tests: `python3 -m unittest discover tests`.
