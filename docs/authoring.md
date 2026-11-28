# Authoring skills

## Create

1. Copy `skills/_template` to `skills/<name>/`.
2. Edit `SKILL.md` frontmatter: `name` and `description`.
3. Keep the body under ~500 lines; put detail in sibling markdown files.
4. Optional scripts go in `scripts/` with relative paths only.

## Description

Write in third person. Include what the skill does and when to use it (trigger terms).

## Naming

Lowercase letters, numbers, hyphens. Max 64 characters. Prefer verbs/tasks: `review-pr`, not `helpers`. Personal archive skills may use `my-*`.

## Invocation

Default template sets `disable-model-invocation: true` so the skill loads when explicitly named. Omit that field only when the agent should auto-apply from ambient context.

## Quality checklist

- Triggers in `description` (what + when); add negative triggers when ambient would over-match
- Keep ambient skills short — every line costs tokens on common backend work
- Explicit skills: include at least one concrete Example
- Personal skills: Privacy + Don't; ask before clone/path guess
- Optional: Output shape, Don't (and ownership lines when skills overlap)

## After adding a skill

```bash
python install.py --force
python install.py --check
```
