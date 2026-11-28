---
name: bump-dependencies
description: Safely updates project dependencies across Gradle, npm/pnpm/yarn, or pip, then verifies with build/tests. Use when the user asks to bump, refresh, or update dependencies — not for routine feature work.
disable-model-invocation: true
---

# Bump dependencies

Explicit-invoke workflow. Goal: update dependencies with a verifiable result, not a blind mass bump.

## Steps

1. Detect the package ecosystem(s) in the repo root / modules (`build.gradle.kts`, `package.json`, `requirements.txt` / `pyproject.toml`, etc.).
2. Prefer the project's native update path:
   - **Gradle**: version catalog / BOM / Spring dependency management first; avoid scattering versions across modules
   - **Node**: lockfile-aware update (`npm`/`pnpm`/`yarn` as used by the repo)
   - **Python**: update the declared deps file, then refresh the lock/venv the repo already uses
3. Apply updates in a focused change set. Prefer patch/minor first unless the user asked for majors.
4. Build and run the repo's usual verification (compile + tests, or the documented CI-equivalent local commands).
5. Report:
   - what changed
   - what failed and how it was fixed or rolled back
   - any majors / breaking notes still pending

## Rules

- Do not commit or push unless the user asks
- Do not disable tests or weaken assertions to make bumps "pass"
- If a major bump needs code changes, keep them minimal and call them out
- Multi-ecosystem monorepos: bump one ecosystem at a time unless the user wants everything

## Output shape

```text
Ecosystem:
Updated:
Verification:
Follow-ups:
```
