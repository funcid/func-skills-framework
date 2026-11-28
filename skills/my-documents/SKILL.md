---
name: my-documents
description: Locates and reads the owner's personal documents archive (GitHub repo `documents`). Use when the user asks for personal docs, files from that archive, or to find something stored there — not for project source code.
disable-model-invocation: true
---

# Personal documents archive

## Location

- Local (typical): `~/Documents/GitHub/documents` (Windows: `%USERPROFILE%\Documents\GitHub\documents`)
- Remote: the owner's GitHub repo named `documents` under their personal account
- If missing locally: `git clone` that repo into the GitHub folder above, then continue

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
- Modify or delete archive files unless the user explicitly asks
