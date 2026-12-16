# Finished task cards (archive)

> Moved out of `TASKS.md` on 2026-12-06 so the live file lists only open work. Rows and card details are kept verbatim; PR numbers are the record.

## Finished cards

| # | Task | Status | Repo(s) |
|---|---|---|---|
| T46 | Streaming answers (`/chat` SSE) | **superseded 2026-12-05** by T80 (server#142 `POST /chat/stream`, mobile#79) | vehicle-server |
| T50 | After-run eval vs T41 baseline, `docs/test-results/` write-up, STATUS handoff | **superseded** by T78 (frozen held-out set + CI gate, server#140) and the per-run eval write-ups in defs `docs/test-results/chat-eval/` | defs, workspace |
| T55 | Eval set growth (follow-ups after T44, symptoms after v0.32.0 repin) + a CI regression gate with a recorded fake LLM | **done** by T41 + T78 (held-out 50/locale, bootstrap CIs, CI gate server#140) | vehicle-server |
| T56 | Repin defs v0.32.0/v0.33.0 in server (+ `/faults` serves `complaints` and `complaints_i18n`), mobile (alert rules Dart), manifest | **done 2026-11-26** (server#100, workspace#242; mobile repin went with T49) | server, mobile, workspace |
| T67 | Renode boot test of the CubeMX-generated images (H743 + G474) in CI: boot, FreeRTOS tasks (rt-core), watchdog kick, FDCAN frames on a virtual bus; catches first-boot failures before the boards arrive | **done** (Renode boot test on rt-core main `fa4b642`, extended with the T77 boot outputs) | rt-core, safety-node |
| T70 | CubeMX CLI reference (headless `-q` scripts: `popupwrapper set` first, `loadboard <board> nomode`, `get mode available <IP>`, `config saveas`, `csv pinout`, kill guard) as a shared reference or skill so later sessions do not re-probe | **done** (folded into defs `docs/ideas/cubemx-cli.md` §4, Gemini run 6 review) | workspace |
| T72 | llama.cpp prompt/KV cache reuse for the fixed system prompt + tool specs; measure time to first token on the 1.5B model before/after with chat-eval | **done** (Gemini run 6: keep `-np 1`, no TTFT gain from `-np 2`; server#115 local preset `cache_prompt`; defs `docs/test-results/chat-eval/2026-11-27-multiturn-cache-round2/`) | server, linux-node |
| T77 | T13 subset that needs no board, from the open lists of `cubemx/README.md` in rt-core and safety-node ("Must fix before first power-on"): `_sbrk` stub that always fails + a CI `nm` gate rejecting `malloc`/`_sbrk` in the image; reset cause read and cleared at boot (rt-core `RCC->RSR`, safety-node `RCC->CSR` + IWDG reset count in `.noinit`, reported in 0x082 per the safety review); fault-handler safe state made push-free (`static inline always_inline`); boot-time FDCAN kernel-clock + NBTP read-back through `can_timing_ok()` before `HAL_FDCAN_Start`; safety-node boot check of `FLASH->OPTR` / IWDG / BOR. Host tests + Renode where possible. Invariant 8: `safety-reviewer` before merge. DTCM/DMA + MPU and the watchdog refresh policy stay with T13 proper | **done 2026-11-28** (rt-core#98, safety-node#32; two safety-review rounds each) | rt-core, safety-node |
| T78 | Eval hardening (D-149, `llm-edge-engineering.md` §5): frozen human-written held-out question set (tr + en) next to the generated dev set, bootstrap confidence intervals, 3 seeds, and a CI gate (forbidden hits = 0, guard failures = 0, tool accuracy not below the floor); report dev vs held-out separately (today 86-90 % vs 58-61 %) | **done 2026-12-04** (server#140, defs#256: frozen held-out 50/locale, bootstrap CIs, CI gate) | server, mcp, defs |
| T53 | Embedding intent router before the LLM (GBNF part done earlier by T59) | **done 2026-12-16** (server#154 opt-in `VEHICLE_CHAT_EMBED_ROUTER`, default off; defs#276: dev neutral, held-out +2 en / -2 tr, forbidden 0, about 9 ms per question) | vehicle-server |
| T45 | No-dead-end ladder + follow-up chips (D-128 item 5) | **done 2026-12-13** (server#103 chips + symptom matcher, data card; server#153 the two missing rungs: another ride or the whole ride when the asked one has no data, and a clarifying question instead of a flat refusal) | vehicle-server |
| T85 | LLM routing + cloud redaction (D-149) | **done**, closed by a check on 2026-12-13 (server#138, #139): every cloud provider is built behind `gate()`, which redacts every outbound string; leak tests with golden prompts and Hypothesis properties. The cloud host is still open (Q-046) | vehicle-server |
| T1 | Repin defs **v0.29.0** everywhere + `manifest.yaml` | **done 2026-11-19** (server#75, ml#23, linux-node#19, analyzer#66, mobile#39, conn#52, rt-core#78, safety-node#19 with safety-reviewer APPROVE; workspace#224) | — |
| T2 | Server branch chain d106 → dq-mask → coast-down → nrc78 → faults-api | **done 2026-11-19** (server#76–#80; mcp `list_fault_catalog` verified against a local server) | vehicle-server |
| T3 | rt-core dq-mask merge-up + W4 residuals + golden resync | **done 2026-11-20** (rt-core#79, #80; golden 0 mismatches; M7 +1.8 KB flash, +2.9 KB RAM) | vehicle-rt-core |
| T4 | linux-node reads `Baudrate` from `platform.dbc` | **done 2026-11-19** (linux-node#20, `--platform-bitrate` removed) | vehicle-linux-node |
| T7 | Q-016 node-health (D-108) | **done 2026-11-19**: rt-core/safety-node regen with T1; linux-node#21 `vehicle-linux-node-nodehealth` panel. Open: Pi/databroker run confirms a fresh timestamp per 100 ms heartbeat | rt-core, safety-node, linux-node |
| T15 | Analyzer tests in CI | **done** (analyzer `ci(test)` T15 + ui-tests) | vehicle-analyzer |
| T18 | ~~Mailbox lockstep check~~ | moot: mailbox retired by D-118 | — |
| T19 | conn parity with D-116 | **done 2026-11-21** (conn#53 quiet window, #56 item 2 non-0x62 FF ends the read, #57 item 3 invalid FFs never hold) | vehicle-connectivity-node |
| T20 | defs v0.30.0 + consumers | **done 2026-11-22**: defs#178 (tag v0.30.0), rt-core#89 `features/safety_hb` 0x082 monitor → SAFETY_HEARTBEAT_LOST (NO_NEW_DATA only, grace from the first pass), generated DIAGNOSTIC_ONLY flags, checked 0x020 pack; rt-core#90 CI confinement greps + hostile-stream test; safety-node#23/#24; safety-reviewer APPROVE on all. Open: HIL `safety_hb_boot_race`, `platform_0x082_babble` (Q-009) | rt-core, safety-node |
| T21 | Hardware docs for D-118 | **done 2026-11-19** (defs#175, #177; workspace#225 KiCad modules). Every VERIFY line (header positions, solder bridges, DMA, G474 BOOT0 option bytes, G431 fallback, G474 morpho table) goes to T6 | vehicle-defs, workspace |
| T22 | One position rule (D-076) | **done 2026-11-22** (defs#179; server#84, ml#27, mcp#27 vendored + sha256 pin, linux-node#28 canonical rule + its stricter local altitude-change filter; no repo less strict) | defs, server, mcp, ml, linux-node |
| T23 | conn: split `HondaCANModule.cpp` | **done 2026-11-19** (conn#54, pure moves verified by line multiset; SF check deduped; 296/296 native tests) | vehicle-connectivity-node |
| T24 | CI supply chain + org settings | **done 2026-11-22**: SHA pins, gitleaks, pin-check, Renovate config (10 repos + defs#181), `ci-ok` aggregate + CI-5 weekly audits (11 PRs), rulesets + secret scanning/push protection on all public repos (D-120, `scripts/rulesets/`). **User:** install the Renovate GitHub App; vehicle-server/vehicle-ml are private, so no rulesets/secret scanning on the free plan (make public per D-033 or buy a plan) | all repos |
| T25 | Quality research pass for every deduction in `QUALITY.md` | done 2026-11-17 (R1–R4 folded into QUALITY.md, cards T26–T35) | vehicle-workspace |
| T27 | rt-core module split + lizard ratchet; vector manifest | **done 2026-11-21** (rt-core#81–#86: lizard gate, derived_core/windows/d103/ride split by verified moves, vector manifest; only `uds_client_core.c` (967 lines) left in the size baseline). Open: FW-3 vector compaction | vehicle-rt-core |
| T30 | Python gates | **done 2026-11-21** (mcp#24, ml#24, linux-node#22, server#82) | server, mcp, ml, linux-node |
| T31 | Adversarial tests | **done 2026-11-22** (server#85/#86, mcp#28, analyzer#75/#76): ASVS auth matrix, upload cases, Hypothesis, Schemathesis, fast-check; 12 real bugs fixed (server 500s → 422, regex newline/Unicode digits, deep-JSON recursion, MCP fence escape, SLCAN 29-bit ids, unbounded buffer, CSV extended flag). Mutation (opt-in): server 473/589, analyzer 80.4 %. Open: CSV cell with a newline (`it.fails`), server 4xx bodies vs OpenAPI | server, mcp, analyzer |
| T32 | Edge hardening | **done 2026-11-20** (linux-node#23 systemd exposure gate, #24 digest-pinned Kuksa/provider + container hardening). Open: Pi run (user, steps in `deploy/README.md`) | vehicle-linux-node |
| T33 | Analyzer quality (WEB-1..4) | **done 2026-11-20** minus CSP (analyzer#67–#71; lint ratchet 302 warnings, coverage floors, zod streams, App.tsx 633→250). Open: CSP (user), REST clients to zod, sessionClient/UdsPanel >600 lines, cargo-deny | vehicle-analyzer |
| T40 | Assistant run (2026-11-25, user: "start every optimisation that makes the LLM and the MCP layer work properly and connect them; don't stop, resume when tokens renew"): see the T40-T50 block under Card details. Defs v0.32.0 complaints (defs#197) + tag + repin server/mcp/manifest | **done 2026-11-26** (defs#197 → v0.32.0, defs#199/#200 → v0.33.0; server#100 repin + `/faults` complaints; workspace#242 manifest) | defs, server, mcp, workspace |
| T41 | Chat eval harness + baseline run (tool-choice accuracy, guard pass, latency p50/p95, local model) | **done 2026-11-26** (server#99 `vehicle-server chat-eval`, 44 questions per locale; baseline defs#201) | vehicle-server, defs `docs/test-results/` |
| T42 | MCP/LLM efficiency: MCP session pool, compact router menu, stable cached prefix, per-ride tool cache, template-first, llama `-np 1`/`cache_prompt`, Anthropic `cache_control` | **done 2026-11-26** (server#101: router, template-first answers + output filter, MCP session pool, per-user tool cache, compact prompt, Anthropic cache_control; tool accuracy 45 % → 100 % en / 43 % → 100 % tr, forbidden patterns 19/14 → 0, p95 21-29 s → ~2 s; same-author question set, held-out set open) | vehicle-server, vehicle-linux-node |
| T43 | vehicle-mcp: labelled compact results, small-model tool descriptions, `get_data_card`, `check_symptom` (D-127) | **done 2026-11-26** (mcp#30 specs −49 %, labelled results, `get_data_card`, `check_symptom`; mcp#31 multilingual IDF matcher; data-only unconfirmed matches in progress, D-127 addendum defs#202) | vehicle-mcp |
| T44 | Conversations + memory (D-128 items 1-3, 6): store, API, carried state, follow-up resolution, budgets, user memory, FTS search | **done 2026-11-26** (server#103: conversations, memory, follow-ups 10/10, chips, budgets, symptom fallback) | vehicle-server |
| T47 | Mobile: chat list, temporary chat, chips, memory settings, streaming (functional only; look waits for Q-039) | **done** (mobile#55: conversation list, temporary chat, chips, memory UI; streaming moved to T80) | vehicle-mobile |
| T48 | D-129 alert rules in defs (schema + codegen Python/Dart) | **done 2026-11-26** (defs#199, 5 PROVISIONAL rules, Python + Dart) | vehicle-defs |
| T49 | D-129 evaluator on vehicle-server live stream + `/alerts/stream` + `anomaly` notifications; mobile banner + P1 voice | **done 2026-11-26** (server#102 engine + SSE + replay; mobile#54 banner + P1 voice + mutes; verified end to end) | vehicle-server, vehicle-mobile |
| T51 | D-130 redesign PR 2 (assistant logbook transcript, data cards, chips, Logbook/Garage/Ride screens, AlertBanner) | **done 2026-11-26** (mobile#50-#54); banner overlays the header → Gemini G2-3 | vehicle-mobile |
| T57 | D-131 explain mode, server side: "why/is it normal" intent + follow-ups, compact `explain_context` (≤ 500 tokens for the local model), template explanation on the small model, LLM prose on ≥ 4B/cloud, cited web research via the provider's own search with consent; defs + server expose per-signal reference values with status/source for `explain_context.references` | **done 2026-11-28** (server#122) | defs, server, mcp, mobile |
| T58 | Ride LLM stage 0 (D-132): eval hardening (≥ 300 generated + ~100 frozen human en/tr cases, red-team "safe to ride" set, bootstrap CIs, CI gate guard failures = 0) + base-model bake-off Qwen2.5-1.5B / Qwen3-1.7B / Qwen3-4B on the Mac and the Pi | **done** (D-137 chose Qwen2.5-1.5B as the stage-0 base; STATUS 2026-11-28) | server, ml, defs test-results |
| T59 | Ride LLM stage 1: grammar-constrained (GBNF) tool choice in llama.cpp | **done 2026-11-28** (server#125); **measured 2026-11-29** (defs#237): decision keep `VEHICLE_LLM_TOOL_GRAMMAR=auto` | server |
| T60 | Ride LLM stage 2: hybrid retrieval (SQLite FTS5 + sqlite-vec, multilingual-e5-small, RRF) over catalog phrases and repo docs with citations; local-only indexer for the rider's own manuals (git-ignored, CI check against committed PDFs/quotes) | **done 2026-11-26** (mcp#34 hybrid RAG); quality pass → Gemini G2-2 | mcp, server |
| T61 | Ride LLM stage 3: knowledge-graph tables + tools (signal ↔ subsystem ↔ fault ↔ symptom ↔ check) over defs | **done 2026-12-06** (server#149 `kg.py` + `GET /kg/related`, 635 nodes / 877 edges from defs, unconfirmed faults hidden per D-127; mcp#54 `get_related`; chat routing + template server#151) | defs, mcp |
| T68 | Ride event marking in the mobile app ("misfire here", "ramp", "traffic"): timestamped rider marks stored with the ride as consented weak labels for the anomaly model (early part of T65) | **done** (mobile#58, #60: quick picker, offline queue, Logbook view; server marks API) | mobile, server, defs |
| T71 | CI pre-checks on `ext/` branches (zones, lint, tests, `AI-Agent:` trailer, log present) so the Claude review starts from a green baseline | **done** (reusable `ext-precheck.yml` in the workspace, caller workflow in all 12 repos; fix workspace#284) | workspace, all repos |
| T79 | Constrained output everywhere: every tool call and every structured answer goes through a GBNF / JSON-schema grammar on the local model and a schema-validated response on cloud providers; invalid output falls back to the template | **done 2026-12-06** (server#148: tool-choice arguments validated against the tool schema on every provider, enum/bounds/length; invalid -> template, not a breaker failure) | server |
| T80 | Streaming answers: stream the phraser output and hand each finished sentence to TTS (mobile) so the first audio does not wait for the whole answer; measure time to first audio with chat-eval | **done 2026-12-05** (server#142 `POST /chat/stream`, each sentence passes the output filter before it is sent; mobile#79 sentence-by-sentence speech over one route; time to first audio not yet measured on the Pi) | server, mobile |
| T81 | Caching: prompt/KV prefix reuse (T72) plus an answer cache in the server database keyed by normalised question, locale, data snapshot age and model; never cache answers that depend on live values older than their staleness limit | **done 2026-12-06** (server#147: per-user answer cache, key = question + locale + model + tool/result fingerprint + context + prompt hash, every hit re-filtered; Pi latency gain not measured) | server, linux-node |
| T82 | LLM isolation and circuit breaker: systemd limits for `vehicle-llama` on the Pi (MemoryMax, CPUAffinity, Nice, OOMScoreAdjust), stop it at key-off, and a circuit breaker in the server (timeouts, error rate) that switches to template-only answers and recovers by probing; fault-injection test | **done 2026-12-06** (server#146 circuit breaker, template fallback; linux-node#43 vehicle-llama MemoryMax 2560M, core 0 free, OOMScoreAdjust 800, stopped before key-off poweroff); Pi check open (systemd-analyze, real load, polkit) | server, linux-node |
| T83 | Template coverage: move more answer types to templates (facts, units, alerts, comparisons) and keep the LLM for phrasing and open questions; trade-off: deterministic, fast and testable vs. rigid wording and per-language upkeep; measure the template share and the forbidden-hit rate | **done 2026-12-06** (server#150 comparisons + LLM-chosen fact plans template-first; template share +1.5-2 pt on dev/held-out, forbidden 0; defs#264); alert templates wait for an alert tool in chat | server, defs |
| T86 | Mobile: "bike live" state (BLE link up + fresh data within 3 s, D-148) and automatic ride session start/stop from it, with a grace period; no manual start needed | **done in code** (mobile#68: BikeLiveService 3 s, AutoRideSession 60 s grace); not yet verified on the Redmi | mobile |
| T87 | Mobile: assistant dispatcher (D-148) as the default digital assistant: bike live -> our voice assistant (closed vocabulary D-145, intercom SCO capture, STT, TTS back to the intercom), else forward to the standard assistant; button-event diagnostic page first (T1/T2 of `voice-intercom-nav.md`) | **done in code** (mobile#68: dispatcher, native flag, button diagnostic); Redmi tests T1/T2 by the user | mobile |
| T91 | Cockpit UI (D-151) and Kanthaka brand (D-152): theme, assistant screen, logo, blue headers, icons, launch intro (Dhammapada 21 on two lines), fonts Chakra Petch + Archivo | **done 2026-12-04** (mobile#69, #70, #71; defs#257, #258); quote split into two lines goes with T93 | mobile, defs |
| T92 | Every signal on the Signals screen, categorized: one category taxonomy for DIDs, sensors and derived signals in defs data, Dart catalog for sensors + derived (metadata only), Signals screen with category headers and kind/category filters | **done 2026-12-05** (defs v0.36.0 tagged; mobile#77 all 271 signals, mobile#78 landscape two panes) | defs, mobile |
| T93 | Portrait + landscape alignment of every telemetry screen (ride landscape: speed left, rev bar and aligned readouts right; two panes elsewhere), "Listening" mic overlay on every screen, P1/P2/anomaly banner on every screen + voice announcement (P1 at once and preempts speech, P2 and anomaly once), launch quote on two lines; while moving the app shows only the Ride telemetry (navigation hidden), any other signal is asked by voice and shown as a large timed overlay; PROVISIONAL D-129/D-151 amendment for the voice and riding-mode policy | **done 2026-12-05** (mobile#73-#75, #78 + server#141); only the live anomaly-model feed is left (no server producer yet) | mobile, defs |
| T36 | Heartbeat golden wire vectors | **done 2026-11-21** (defs#180, safety-node#20); HIL scenario blocked: Q-009 | defs, safety-node |

## Card details of finished cards


### T40-T50 — Assistant LLM + MCP run (D-127, D-128, D-129)

Measured 2026-11-25 on the Mac (local Qwen2.5-1.5B, 5 synthetic rides): answers 2-14 s, two LLM calls per question (tool choice + phrasing); vehicle-mcp is spawned per request (~0.4 s spawn + initialize + list); the 10 tool specs are ~6.3k characters (~1.6k tokens) in the router prompt of a 4k-context model; failures seen: catalog listed as if faults were active, "duration as speed" unit swap, overheating/idle/symptom questions unsupported. Local run: `local/run-llama.sh` + `local/run-server.sh` (git-ignored `local/`, data in `local/server-data`, logins in `local/secrets/`).
- Order: T40 + T48 in parallel with T41; T42 after server#98; T43 in parallel (mcp repo); T44 → T45 → T46 in vehicle-server (same files, never stacked); T47 after the server API; T49 after T48; T50 last.
- Every optimisation lands with a before/after number from the T41 harness (same question set, same model, same machine).
- Continuous run (2026-11-26, user: "keep developing, one next task after another, until I say stop; if there is nothing else, work on optimising this LLM infrastructure"; "record these and do them"; "you will also do the releases"; "don't stop until I say, I'll leave it open while I sleep"): after T50 continue with T51-T56, then further measured LLM/MCP optimisation. Claude creates the release tags too.
- Resume rule: a new session reads STATUS.md, this block and `gh pr list` for open `claude/*` PRs, then continues with the first card not marked done in the table.

### T1 — Repin defs v0.28.0 (after T0)
- **Scope:** `manifest.yaml` pins (defs v0.28.0, analyzer v0.3.0, conn v0.5.0, mobile v0.5.0); each consumer's `external/vehicle-defs` submodule to v0.28.0, one PR per repo, merge main between dependents.
- **Order:** server first (T2's `claude/d106` reads `throttle_torque_lag_min_samples`; without the repin `test_summary_inputs` fails), then rt-core, linux-node, mobile, conn, analyzer, safety-node (safety-reviewer on the regen), ml, hil-bench. mcp has no submodule.
- **Verify:** each repo's CI green (`defs tag check` step), `python3 scripts/worktrees.py` clean after merges.

### T2 — Server branch chain
- **Preconditions:** T1 server merged. Branches exist in `vehicle-server/.claude/worktrees/` or as remote `claude/*` branches; check with `gh pr list` and `git branch -r`.
- **Scope, in order, merging main between each:** `claude/d106` (W4 cruise residuals per D-106), `claude/dq-mask` (D-104 `data_quality_mask`), `claude/coast-down` (D-105), `claude/nrc78`, `claude/faults-api` (`GET /faults`, displayable only by default; mcp#20 is already on main and answers "not available" until this lands).
- **Verify:** `uv run pytest` per PR; golden vectors unchanged unless the PR says otherwise; vehicle-mcp `list_fault_catalog` returns entries against a local server.

### T3 — rt-core dq-mask + W4 residuals
- **Preconditions:** T1 rt-core merged; rt-core#73 is on main (mailbox aged-frame drop).
- **Scope:** merge main into `claude/dq-mask`, check `VEHICLE_CL250_DERIVED_INPUT_MAX` 7 and `SENSOR_COUNT` 19 against the generated headers; implement the two W4 residuals (`throttle_torque_lag` NA when polls are too slow, D-106) in `features/derived`; resync golden vectors from the server reference (server#52+ selection). D-088 RAM budget: report the delta.
- **Verify:** host tests, cppcheck/MISRA + `gcc -pedantic` locally before push (memory: local-ci-before-push), golden 100 % exact; safety-reviewer not needed unless a safety module is touched.

### T4 — linux-node Baudrate
- **Scope:** `vehicle-linux-node-can platform` reads the `Baudrate` DBC attribute (defs#158) instead of `--platform-bitrate`; drop the note in `deploy/README.md` and CLAUDE.md.
- **Verify:** `uv run pytest`, CI `kuksa-replay` job.

### T15 — Analyzer test types in CI
- **Scope:** add `npx tsc -p tests/tsconfig.json --noEmit` as a non-blocking CI step (the three `src/` errors it reports come from vite defines and Tauri types; either give the tests tsconfig the `vite-env.d.ts` types or filter to `tests/`).
- **Verify:** CI job output shows 0 errors under `tests/`.


## T0 — Release tags (done 2026-11-15)

Done 2026-11-15 by Claude on the user's order (plus defs v0.29.0). The version PRs were merged (analyzer#51, conn#47, mobile#34; defs#146-#155). Run:

```bash
gh release create v0.28.0 -R vehicle-platform/vehicle-defs --target main --title v0.28.0 --generate-notes
gh release create v0.3.0  -R vehicle-platform/vehicle-analyzer --target main --title v0.3.0 --generate-notes
gh release create v0.5.0  -R vehicle-platform/vehicle-connectivity-node --target main --title v0.5.0 --generate-notes
gh release create v0.5.0  -R vehicle-platform/vehicle-mobile --target main --title v0.5.0 --generate-notes
```

Then say "tags ready" and start T1.


## Night run 2026-11-28 (Claude) — resume here

Order (hardware critical path first; Gemini run 8 runs in parallel from `external-ai/tasks/2026-11-28-gemini-long-run-8.md`). Mark each line done with its PRs; a new session resumes at the first open line.

1. ~~Close Gemini run 7~~ **done** (defs#221-#225, server#117, workspace#272/#273). Rules sync per repo still open: Gemini run 8 is working in the root checkouts.
2. ~~**T77**~~ **done** (rt-core#98, safety-node#32; two safety-review rounds each, APPROVE WITH CHANGES applied). The board-free T13 subset (rt-core first, then safety-node; draft PRs, `safety-reviewer` before merge). T67 Renode boot is already on main (rt-core `fa4b642`); extend its checks with T77's boot outputs.
3. ~~STATUS refresh~~ **done** (with the v0.34.0 manifest pin).
4. ~~**T71**~~ **done** (workspace#274 reusable workflow + 11 caller PRs pinned to a workspace commit). First real run: the next `ext/` push.
5. ~~**T58 follow-ups**~~ **done** (server#119 stop-label scoring, defs#228 D-137 base model). the Turkish `labels.stop` vs dev `advice` forbidden-pattern clash; record the base-model choice as a PROVISIONAL decision from the bake-off numbers.
6. ~~**T57**~~ **done** (server#122).
7. ~~**T70**~~ **done** (already folded into `docs/ideas/cubemx-cli.md` §4 in the run 6 review).
9. **Platform-bus bit-rate constant** — defs#229 merged (v0.34.0 prepared, `PLATFORM_BITRATE`); **v0.34.0 tagged 2026-11-28** (user approved). Repin **done** (rt-core#100, safety-node#34; safety-reviewer APPROVE WITH CHANGES applied; manifest pin workspace#277).
10. ~~**T59**~~ **done** (server#125, grammar-constrained tool choice; live measurement done in G9-1b, defs#237; decision: keep `VEHICLE_LLM_TOOL_GRAMMAR=auto`).
11. ~~**D-138 software side**~~ **done** (defs v0.35.0 #239 + amendment #241, rt-core#102, linux-node#41; charging balance → proposal #240). Next on this list: T13 glue when the boards arrive (key-off glue + D-139 bus-off cap), Gemini run 9 review when the user says it is finished.
8. Gemini run 8 reviewed and closed (workspace#279); still open for Claude: the guard patterns from G8-5 and the RAG default from G8-3 (Claude changes both). **G8-5 guard done** (server#131); **G8-3 structural RAG fix done** (mcp#48: unconfirmed per-entry groups + data_only demotion 0.25, Turkish data_only rank-1 27/76 to 3/76). Still open: G8-7 re-measure.

