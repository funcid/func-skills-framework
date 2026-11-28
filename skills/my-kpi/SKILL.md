---
name: my-kpi
description: Reads the owner's completed-task history from the personal `kpi` GitHub repo (seasonal reports and README tables synced from Todoist). Use when the user asks what they finished, seasonal progress, or task history — not for modifying Todoist unless separately asked, and not for the personal documents archive.
disable-model-invocation: true
---

# Personal KPI / completed tasks

## Location

- Local (typical): `~/Documents/GitHub/kpi` (Windows: `%USERPROFILE%\Documents\GitHub\kpi`)
- If that path is missing: ask the user for the local path or clone URL. Clone only after they confirm. Do not guess the GitHub owner or clone blindly.

## What to read

1. Root `README.md` — newest completed-task table and links to seasons
2. `reports/<season>/` — archived seasonal reports
3. Prefer these files for history. For *live* Todoist state, use the Todoist integration/MCP if available; don't assume repo scripts have API tokens in the agent environment

## Seasonal progress

When the user asks to refresh or summarize seasonal progress/goals:

1. Read goals from the documents archive (typical path `~/Documents/GitHub/documents`, or via `my-documents`) when goals live there.
2. Cross-check against kpi README / seasonal reports.
3. Use live Todoist only if the MCP/integration is available; otherwise stick to repo history and say so.

## How to answer

- Filter by date range, season, or keyword when the user specifies
- Summarize; quote individual task lines only when useful
- Keep third-party/personal names out of public artifacts; in private chat, repeat task text as stored if the user needs it

## Privacy

- This history is personal. Don't publish raw task dumps to public channels or other repos.
- Ignore `.env` and tokens; never commit them elsewhere.

## Don't

- Use this skill for the personal documents archive (scans, PDFs, folders) — that is `my-documents`
- Regenerate reports or call Todoist APIs unless the user asks
- Treat this as a substitute for calendar/medical/legal records

## Examples

User: "Что я закрыл в этом сезоне?" → open kpi `README.md` and the current season under `reports/`, summarize; if they also ask about goals, pull goals from documents and cross-check.
