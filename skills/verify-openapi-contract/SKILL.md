---
name: verify-openapi-contract
description: Compares OpenAPI/Swagger specs to implemented HTTP handlers and reports contract gaps. Use when the user asks to verify endpoints against a spec, check OpenAPI coverage, or draft curl from a contract — not for generating full clients or rewriting the API.
disable-model-invocation: true
---

# Verify OpenAPI contract

Explicit-invoke workflow. Goal: show where the spec and code disagree, not regenerate the stack.

## Instructions

1. Locate the spec: chat attachment, `Downloads`, or repo paths matching `openapi*` / `swagger*`. If several candidates, ask which one.
2. Extract operations: HTTP method + path (and `operationId` when present).
3. Find implementations in the current repo: controllers, routers, or generated API interfaces — follow existing project conventions.
4. Diff into three buckets: matched, in-spec-only (missing in code), in-code-only (extra vs spec). Note path/method/status mismatches on matched rows when visible.
5. Optionally draft a few curl skeletons for gaps or critical matched ops — only when useful; do not dump every operation.
6. Do not regenerate clients or change the API unless the user asks.

## Don't

- Invent missing business rules from the spec alone
- Commit secrets from staging/example payloads
- Expand into UI/frontend contract work

## Output shape

```text
Spec:
Matched:
Missing in code:
Extra in code:
Follow-ups:
```

## Examples

User: "Проверь онбординг по OpenAPI" → load the onboarding YAML, map method+path to handlers, report Missing/Extra/Matched, and offer 2–3 curl skeletons only for gaps or mismatches.
