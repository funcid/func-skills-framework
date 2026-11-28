# Cursor adapter

Canonical skills live in `../../skills/`. This folder documents how Cursor consumes them.

## Default install path

`install.py` links each skill into:

```text
~/.cursor/skills/<skill-name>
```

Override with `FUNC_SKILLS_TARGET` or `python install.py --target <path>`.

## Do not use

- `~/.cursor/skills-cursor/` — reserved for Cursor built-ins
- Project `.cursor/skills/` — only for repo-specific skills shared with teammates

## Agent Store

Cursor may also sync a personal Agent Store. Treat this git repo as source of truth; if you use the store, mirror from here rather than editing store copies first.

## Symlinks on Windows

Enable Developer Mode (or run elevated) so `install.py` can create directory symlinks. Otherwise it copies and you must re-run install after pulls that change files.
