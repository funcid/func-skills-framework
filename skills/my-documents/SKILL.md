---
name: my-documents
description: Locates and reads the owner's personal documents archive (GitHub repo `documents`). Use when the user asks for personal docs, files from that archive, or to find something stored there — not for project source code or KPI/task history.
disable-model-invocation: true
---

# Personal documents archive

## Location

- Local (typical): `~/Documents/GitHub/documents` (Windows: `%USERPROFILE%\Documents\GitHub\documents`)
- If that path is missing: ask the user for the local path or clone URL. Clone only after they confirm. Do not guess the GitHub owner or clone blindly.

## How to search

1. List top-level category folders and match the request to a category.
2. Prefer filename / path search, then open only the relevant files.
3. For scans, summarize paths and ask before dumping large or sensitive contents into chat.

## Privacy

- Treat the archive as personal. Don't paste full document contents into PRs, public issues, or unrelated project repos.
- Don't invent company or employer names in summaries — use the folder/file names as they are, or generic labels ("offer letter", "travel booking").
- Never commit secrets from this archive into other repositories.

## Don't

- Use this skill for codebase docs (`README` inside product repos)
- Use this skill for completed-task / KPI history — that is `my-kpi`
- For seasonal progress summaries, goals may live here; pair with `my-kpi` for task history
- Modify or delete archive files unless the user explicitly asks

## Examples

User: "Найди страховку за прошлый год" → list category folders, path-search insurance-related names, return matching paths and ask before pasting full contents.
