# func-skills-framework

Personal agent skills as a portable git repo. Works across macOS, Windows, and Linux. Cursor is one consumer — the skill content is not Cursor-only.

## Quick start

```bash
git clone <your-remote-url> func-skills-framework
cd func-skills-framework
python install.py
python install.py --check
```

Or point any coding agent at this repo and ask it to install — see `AGENTS.md`.

## Layout

```
skills/           # canonical skills (source of truth)
skills/_template/ # copy this to start a new skill
adapters/cursor/  # Cursor-specific notes
docs/             # authoring guide
install.py        # cross-platform installer
AGENTS.md         # instructions for agents
```

## Included skills

| Skill | Invoke |
|---|---|
| `kotlin-spring-defaults` | ambient backend work |
| `bump-dependencies` | explicit |
| `verify-openapi-contract` | explicit |
| `my-documents` | explicit |
| `my-kpi` | explicit |

This repo is public. Skills stay generic: no employer/client names, no private URLs.

## Requirements

- Python 3.9+
- Cursor (or another agent that reads `SKILL.md` folders)

On Windows, enable Developer Mode for symlinks (recommended). Without it, install falls back to copy.
