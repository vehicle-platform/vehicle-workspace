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
  - vehicle-defs:ext/gemini-router-phraser
  - vehicle-mcp:claude/rag-unconfirmed
  - vehicle-defs:claude/req-links
  - vehicle-server:claude/no-reassurance
prs:
  - https://github.com/vehicle-platform/vehicle-defs/pull/234
  - https://github.com/vehicle-platform/vehicle-mcp/pull/47
  - https://github.com/vehicle-platform/vehicle-server/pull/128
  - https://github.com/vehicle-platform/vehicle-server/pull/129
  - https://github.com/vehicle-platform/vehicle-defs/pull/237
  - https://github.com/vehicle-platform/vehicle-server/pull/130
  - https://github.com/vehicle-platform/vehicle-defs/pull/243
  - https://github.com/vehicle-platform/vehicle-mcp/pull/48
  - https://github.com/vehicle-platform/vehicle-defs/pull/242
  - https://github.com/vehicle-platform/vehicle-server/pull/132
  - https://github.com/vehicle-platform/vehicle-workspace/pull/284
zone: yellow
review: done 2026-11-29 (all Gemini PRs merged, three with Claude fixes; G9-3 measured by Claude after Gemini's quota ran out)
---

# long-run-9 (T59 grammar measurement, eval growth, router/phraser split, knowledge-graph design, traceability tests)

## Goal
Execute `external-ai/tasks/2026-11-28-gemini-long-run-9.md` end to end (G9-0 through G9-6) from up-to-date `main` branches, opening one PR per task on its dedicated `ext/gemini-*` branch with passing local CI and zone checks.

Dependency check at session start (`2026-11-28`): `vehicle-server` `origin/main` is at `7b4ab62` (`#123`); `#125` (T59 `planner.build_grammar_schema`) and `#124` (history messages setting) are not on `main` yet. Per the brief, executing G9-2, G9-3, G9-4, and G9-5 first, then re-checking `vehicle-server/origin/main` for G9-1 before G9-6.

## Changes

Gemini's quota ran out during G9-3. Gemini did G9-0..G9-2, G9-4, G9-5, G9-1a/b and the G9-3 prerequisite PR (router endpoint, vehicle-server#130). Claude did the G9-3 measurement and the close.

- G9-0 / G9-6: this session log (`vehicle-workspace`, `ext/gemini-long-run-9-log`, GREEN).
- G9-2: eval-set growth to 207 dev items per locale (vehicle-server#128).
- G9-1a: tool-choice grammar setting `VEHICLE_LLM_TOOL_GRAMMAR` with telemetry (vehicle-server#129).
- G9-1b: T59 grammar measurement results (vehicle-defs#237).
- G9-4: ride knowledge-graph design (vehicle-defs#234).
- G9-5: traceability and RAG tests (vehicle-mcp#47).
- G9-3 prerequisite: optional router endpoint `VEHICLE_LLM_ROUTER_URL` (vehicle-server#130, branch `ext/gemini-router-endpoint`).
- G9-3 measurement: done by Claude on `ext/gemini-router-phraser` (vehicle-defs#243).

## Result
All Gemini PRs merged; three needed Claude changes (see Claude review). The router/phraser split was measured by Claude: the 0.5B router lowers tool accuracy in every cell and the 1.5B router only adds a second process, so `VEHICLE_LLM_ROUTER_URL` stays unset by default (vehicle-defs#243). `VEHICLE_LLM_TOOL_GRAMMAR=auto` stays.

## Checks
- `python3 scripts/check_zones.py . --base origin/main`: run at close, see the PR.
- Every merged PR had green CI before the merge.

## Unsure about
- G9-2 did not report before/after counts as the brief asked; no catalog-match test pins the 47 new items.
- Latency numbers in the split measurement are single-run and order-confounded.

## For Claude
- Held-out tool accuracy is 58 to 61 % against 86 to 90 % on dev (router/eval tasks T52/T55).
- Re-measure the red-team items after vehicle-server#132 (output filter `advice_reassure`).
- Measure a split with a bigger phraser (Qwen3-4B or a cloud model).

## Claude review
Review done 2026-11-29.

- vehicle-server#128 (G9-2): merged unchanged; the 47 new items were verified. No catalog-match test pins them, and before/after counts were not in the PR as the brief asked.
- vehicle-server#129 (G9-1a): merged with Claude refactor `85ae7f2` (shared `factory.build_local_provider`, simpler parser, provider-error column in the report).
- vehicle-server#130 (router endpoint): merged with Claude merge commit `bcbc213` (router endpoint through `build_local_provider`, dead assertion removed, `VEHICLE_LLM_ROUTER_MODEL` without a URL is now a startup error).
- vehicle-defs#237 (G9-1b): merged with a Claude commit that marks untested latency causes as hypotheses; decision: keep `VEHICLE_LLM_TOOL_GRAMMAR=auto`.
- vehicle-defs#234 (G9-4): merged unchanged; counts spot-checked against defs main (68 entries, 14 subsystems, 31/37 displayable split, 127 symptom edges, 210+210 complaints, 155 derived signals; the referenced eval ids exist).
- vehicle-mcp#47 (G9-5): merged unchanged; `data_only_weight=1.0` was pinned later by Claude's vehicle-mcp#48.
- Rule gap fixed: the ext pre-check rejected Claude's review commits (no `AI-Agent` trailer); vehicle-workspace#284 now accepts Claude co-authored commits.
- Claude's own PRs this session: vehicle-mcp#48 (RAG unconfirmed per-entry groups and data_only demotion 0.25; Turkish data_only rank-1 27/76 to 3/76), vehicle-defs#242 (stale requirement test links and a check), vehicle-server#132 (reassurance filter), vehicle-defs#243 (G9-3 results).
- Open follow-ups: held-out tool accuracy (T52/T55), red-team re-measure after #132, Qwen3-4B or cloud phraser split.

### Second review round (2026-11-29, evening)
Independent re-review (architecture-guard + fact review) of the merged PRs; no blocker, guard untouched. Fixed in follow-up PRs:
- vehicle-server#133: default `/chat` key set pinned (`tool_choice`/`predicted_n` additive, documented); default-off tests assert literal pre-#129 request bodies (the old ones compared the code with itself); router-down tests (connect error, timeout, 503) incl. refusal still refusing, warning log; stale `invalid` scratch cleared per provider; shared `sum_predicted`; safety-ride items require the catalog stop label (item 6 has no stop-advising entry); reassurance regexes handle negations (en/tr).
- vehicle-defs#244: grammar latency table states effective n (17/15/13/7 distinct calls x3) and the latency claim is "not conclusive" with the 328.7/320.4 ms noise reference; local-log markers; the `bcbc213` vs `cdfdc12` merge hash and the D-125 citation fixed; B-r05 held-out hit noted; KG proposal counts, tool-description lengths and the residual rule fixed; matrix row REQ-MCP-RAG-001 updated (still partial).
- vehicle-mcp#49: vacuous snippet bound replaced, duplicate test narrowed, offline test patches `socket.connect`/`getaddrinfo`, shared `built_index` helper.
Open: the deterministic router rules cover every keyword stem, so the keyword fallback after an LLM failure is nearly unreachable (separate look); a randomised arm order is needed before any default-on latency decision.
