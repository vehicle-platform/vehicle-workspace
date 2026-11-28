---
date: 2026-11-28
tool: gemini-cli/gemini-4
topic: long-run-9
repos:
  - vehicle-workspace
  - vehicle-defs
  - vehicle-mcp
  - vehicle-server
branches:
  - vehicle-workspace:ext/gemini-long-run-9-log
  - vehicle-defs:ext/gemini-ride-kg
  - vehicle-mcp:ext/gemini-traceability-tests
  - vehicle-server:ext/gemini-eval-growth
  - vehicle-server:ext/gemini-tool-grammar-setting
  - vehicle-defs:ext/gemini-tool-grammar-results
  - vehicle-server:ext/gemini-router-endpoint
prs:
  - https://github.com/vehicle-platform/vehicle-defs/pull/234
  - https://github.com/vehicle-platform/vehicle-mcp/pull/47
  - https://github.com/vehicle-platform/vehicle-server/pull/128
  - https://github.com/vehicle-platform/vehicle-server/pull/129
  - https://github.com/vehicle-platform/vehicle-defs/pull/237
zone: yellow
review: pending
---

# long-run-9 (T59 grammar measurement, eval growth, router/phraser split, knowledge-graph design, traceability tests)

## Goal
Execute `external-ai/tasks/2026-11-28-gemini-long-run-9.md` end to end (G9-0 through G9-6) from up-to-date `main` branches, opening one PR per task on its dedicated `ext/gemini-*` branch with passing local CI and zone checks.

Dependency check at session start (`2026-11-28`): `vehicle-server` `origin/main` is at `7b4ab62` (`#123`); `#125` (T59 `planner.build_grammar_schema`) and `#124` (history messages setting) are not on `main` yet. Per the brief, executing G9-2, G9-3, G9-4, and G9-5 first, then re-checking `vehicle-server/origin/main` for G9-1 before G9-6.

## Changes

### G9-0 and G9-6 — Session log (`vehicle-workspace`, `ext/gemini-long-run-9-log`, GREEN)
- `external-ai/log/2026-11-28-gemini-long-run-9.md`: opened at session start (G9-0) with `review: pending`; updated and pushed after each task.

## Result
In progress.

## Checks
- `python3 scripts/check_zones.py vehicle-workspace --base origin/main`: pending

## Unsure about
- Pending task execution.

## For Claude
- Pending task execution.

## Claude review
(Filled by Claude's /external-review: findings, fixes, PRs.)
