---
name: my-kpi
description: Reads the owner's completed-task history from the personal `kpi` GitHub repo (seasonal reports and README tables synced from Todoist). Use when the user asks what they finished, seasonal progress, or task history — not for modifying Todoist unless separately asked.
disable-model-invocation: true
---

# Personal KPI / completed tasks

## Location

- Local (typical): `~/Documents/GitHub/kpi` (Windows: `%USERPROFILE%\Documents\GitHub\kpi`)
- Remote: the owner's GitHub repo named `kpi` under their personal account
- If missing locally: clone it into the GitHub folder above

## What to read

1. Root `README.md` — newest completed-task table and links to seasons
2. `reports/<season>/` — archived seasonal reports
3. Prefer these files for history. For *live* Todoist state, use the Todoist integration/MCP if available; don't assume repo scripts have API tokens in the agent environment

## How to answer

- Filter by date range, season, or keyword when the user specifies
- Summarize; quote individual task lines only when useful
- Keep third-party/personal names out of public artifacts; in private chat, repeat task text as stored if the user needs it

## Privacy

- This history is personal. Don't publish raw task dumps to public channels or other repos.
- Ignore `.env` and tokens; never commit them elsewhere.

## Don't

- Regenerate reports or call Todoist APIs unless the user asks
- Treat this as a substitute for calendar/medical/legal records
