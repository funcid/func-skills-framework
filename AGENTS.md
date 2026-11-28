# Agent install contract

When the user points you at this repository and asks to install or update their skills, follow these steps. Do not invent alternate install paths unless the user explicitly overrides them.

## Goal

Make every skill under `skills/` available to Cursor on this machine. Source of truth is this git repo — never copy skill bodies into project `.cursor/skills/` folders.

## Install

1. Ensure this repo is present locally (clone or use the path the user gave).
2. From the repo root, run:

```bash
python install.py
```

On Windows PowerShell the same command works if `python` is on `PATH`. If only the Windows launcher exists, use `py install.py`.

3. Verify:

```bash
python install.py --check
```

Expect each skill directory under `skills/` (except `_template`) to report as linked or present in the Cursor skills target.

## Update

```bash
git pull
python install.py
python install.py --check
```

Re-run install after pull if skill folders were added/renamed. Symlinked installs pick up content edits without reinstall; copies need a fresh install.

## Cursor target

Default target (override with `FUNC_SKILLS_TARGET` or `python install.py --target <path>`):

- All platforms: `~/.cursor/skills`

Prefer symlinks. On Windows, if symlink creation fails (no Developer Mode / elevation), `install.py` falls back to copying and prints a warning. Tell the user so they know updates need re-install until symlinks work.

## Do not

- Put skills in `~/.cursor/skills-cursor/` (Cursor internal).
- Commit machine-specific absolute paths into this repo.
- Treat Agent Store sync as source of truth — this repo is source of truth.
- Duplicate skill content into individual project repos unless the user asks for a project-scoped skill.

## Authoring new skills

Create `skills/<name>/SKILL.md` from `skills/_template/`. Keep names lowercase with hyphens. See `docs/authoring.md`.
