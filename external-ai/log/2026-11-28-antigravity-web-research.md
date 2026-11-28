---
date: 2026-11-28
tool: antigravity/claude-opus-5-5
topic: web-research
repos: [vehicle-server]
branches: [vehicle-server:ext/antigravity-web-research]
prs: [vehicle-server#127]
zone: green
review: done
---

# Explain mode with cited web research (D-131 item 4, card T57)

## Goal
Task file `external-ai/tasks/2026-11-28-antigravity-web-research.md`: when the user's provider is
Anthropic (D-124) and a new per-user web research consent is on, the explain-mode answer may use
Anthropic's server-side web search tool and must cite its sources (title + URL).

## Changes
(Antigravity ran out before writing this section; Claude reconstructed it from its uncommitted diff.)
- `vehicle-server/src/vehicle_server/accounts.py`, `llm_settings.py`, `assistant_api.py`, `api.py`: per-user `consent_web_research` (default off, migration for old rows, `GET/PUT /assistant/provider`, passed to `ChatService` as `researcher`).
- `vehicle-server/src/vehicle_server/chat/providers/anthropic_provider.py`, `base.py`: `research()` request with the `web_search_20250305` tool, `WebResearcher` protocol.
- `vehicle-server/src/vehicle_server/chat/numbers.py`, `answers.py`, `explain.py`, `locales/en.json`, `locales/tr.json`: number guard takes cited text as an extra source, `reading_text`, prompt texts.

## Result
Unfinished: no `service.py` wiring, no citation extraction, no tests, no README, no log text, no commits. Claude finished it (see Claude review).

## Checks
None recorded by Antigravity.

## Unsure about
Not recorded.

## For Claude
Not recorded. Mobile UI for the toggle is out of scope and still open.

## Claude review
Antigravity stopped with uncommitted work and no commits; Claude saved it as a WIP commit and finished it in vehicle-server#127. Status when it stopped: item 1 settings plumbing done (untested); item 2 query allow-list missing; item 3 citations missing; item 4 only the `cited` number-guard parameter; item 5 only `max_uses`; item 6 missing. No scope creep (`accounts.py` migration and `api.py` researcher passing are needed). No security issue found in the diff; the missing allow-list was the risk, now enforced in `chat/research.py` and tested. English-only holds (Turkish only in `tr.json`). Log was in the wrong repo (server worktree); moved here. Tool name and block format re-checked 2026-11-28 (docs page and `anthropic` 2.14.0 types; re-check before use). Open: the mobile toggle is out of scope; whether the cited-text number source should also include search result titles (not done, deliberately).

## Claude review (main session, 2026-11-28)

Reviewed the final diff of vehicle-server#127: consent gate (`assistant_api.chat_researcher`: user token + own Anthropic provider + consent on), query allow-list (`chat/research.py`), citations only from `web_search_tool_result` URLs, guard re-check before search, fallback on every failure. GitHub CI green (test, docker-build, gitleaks); `ext-precheck` fails only on the missing `AI-Agent:` trailer of the Claude commit (not enforced). Merged. Open for the user: mobile toggle UI, titles as a number source, tool version `web_search_20250305`, structured `sources` field.
