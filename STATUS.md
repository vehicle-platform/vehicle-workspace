# STATUS — session handoff

> Keep it short (≤60 lines). Updated by the `/handoff` skill. "Recent sessions" keeps at most 5 one-line entries; drop the oldest. The task cards live in `TASKS.md`; this file says where we are, the cards say how.

**Phase:** 0 hardware build (user) · rider assistant + Ride LLM run (T40-T66, continuous mode: Claude merges, prunes and tags; usage kept ≤ 85 %: ≤ 2 parallel agents)
**Last updated:** 2026-11-28

## Where we are

- **12 platform repos** + `vehicle-workspace`, public (D-033). Decisions up to **D-137** (D-127..D-134, D-136 and D-137 PROVISIONAL; D-137 Ride LLM stage-0 base model Qwen2.5-1.5B; D-133 ride marks, D-134 clock trees, D-135 visibility split, D-136 edge deployment stays Compose until T75); open questions up to **Q-040**. defs **v0.34.0** released 2026-11-28 (`PLATFORM_BITRATE` from `platform.dbc`; v0.33.0: complaints + `faults/i18n/tr.yaml` + `engine_mechanical`, alert rules ALR-001..005); manifest pins v0.34.0, rt-core + safety-node take it (`claude/platform-bitrate`), server v0.33.0, other consumers still v0.31.0 (no need yet).
- **Rider assistant (server main):** deterministic router + template-first answers + output filter + vehicle-mcp session pool + per-user tool cache (server#101; chat-eval 44 q/locale: tool accuracy 45 → 100 %, forbidden 19 → 0, p95 ~2 s; same-author set = optimistic); stored conversations, memory facts, deterministic follow-ups, chips, token budgets, symptom fallback (server#103, follow-ups 10/10); `/chat` reports the answering model (server#98); demo scenarios `tests/make_demo_session.py --scenario` (baseline, highway, city-hot, weak-charging, cold-start).
- **vehicle-mcp main:** small specs, labelled `{name,unit,value,label}` results, `get_data_card`, `check_symptom` (multilingual IDF matcher, data-only for unconfirmed entries, D-127 addendum), `explain_context` (D-131 context: reading, conditions, history, catalog), `search_knowledge` hybrid RAG (FTS5 + sqlite-vec + multilingual-e5-small ONNX, RRF; extra `rag`; retrieval quality moderate).
- **In-ride alerts (D-129):** server#102 engine + `GET /alerts/stream` SSE + `/ws/live` `alert` + `anomaly` notifications + replay on ingest; mobile#54 banner + P1 voice + mutes. Verified end to end on the Mac (overheat mock: alert ~30 s, clear ~60 s).
- **Rider UI redesign (D-130):** mobile#50-#54 (Instrument Sans + Barlow Semi Condensed, Garage/Logbook/Assistant, rail + Cmd+K on web, ARB en/tr, locale-aware numbers/dates/voice). Known: the alert banner overlays the page header (fix in Gemini G2-3).
- **Ride LLM (D-132):** anomaly ML detects, LLM interprets, they interact via tools (item 1a). Research brief `docs/ideas/ride-llm.md`; stages T58-T65; Q-040 (training-data teacher) open, default = templates + Apache-2.0 open-weight teacher.
- **External tools:** Gemini runs 1-7 reviewed and merged (run 7 closed in workspace#273; run 6: T72 cache round 2 `docs/test-results/chat-eval/2026-11-27-multiturn-cache-round2/` (keep `-np 1`, no TTFT gain from `-np 2`), marks in `/chat` server#113 (template only, notes kept out of LLM context), `vehicle-server marks export` server#114, `docs/ideas/multi-node-sil.md`, analyzer coverage 95 % + floors ratcheted, humanised MCP labels mcp#41; follow-up server#115 local preset cache_prompt). Every PR needed Claude fixes; lessons are hard rules in `external-ai/AGENTS.base.md` §3. **Run 8 finished, in review** (log `external-ai/log/2026-11-28-gemini-long-run-8.md`, 12 PRs + workspace#275: marks device time axis, marks weak labels, RAG Turkish tune, label echo audit, guard recall, Kuksa macOS draft, cache round 4, traceability matrix). `ext/**` branches now get the T71 CI pre-check (workspace#274). Gemini works in the root checkouts, so Claude stays in worktrees until its log PR is open.
- **Local Mac stack (git-ignored `local/`):** `local/run-llama.sh` (Qwen2.5-1.5B, `-np 1`), `local/run-server.sh` (chat on, mock live, `VEHICLE_LIVE_MOCK_SCENARIO`), data `local/server-data` (8 synthetic rides), logins in `local/secrets/`, RAG index `local/knowledge/live.sqlite`, web build at http://127.0.0.1:8000/app/. Pi `vehiclepi.local` was unreachable this session.

## Next up (in order)

Roadmap agreed 2026-11-26: the software is ahead of the hardware and everything is validated on synthetic data only, so the priority is the hardware critical path (T6 → T13 → G1 capture/T16 → first rides → T14) and checking existing work before the boards arrive; T62-T64 wait for real data.

0. **Gemini run 8 review** (`/external-review`, running 2026-11-28); afterwards Claude changes the G8-5 guard patterns and the G8-3 RAG default. The night-run list in `TASKS.md` is the resume point.
1. **T13 wiring of the CubeMX images** (images merged 2026-11-27: rt-core#95, safety-node#29; the board-free subset T77 merged 2026-11-28: rt-core#98, safety-node#32 (`_sbrk` stub + nm gate, reset cause, push-free safe state, FDCAN timing read-back, option-byte check); unverified on hardware; Renode boot test in CI): wire the generated init behind `hal/` with `/feature-module`; the open items are the unchecked boxes of each `cubemx/README.md` (no heap: drop `heap_4`/`_sbrk`, extended filters, TX FIFO + stale frames, always_inline safe state, reset cause, option-byte check, immobilizer boot = unknown + 10 s timer). Before first power-on: the README pre-power-on checklists. `safety-reviewer` again for every invariant-8 file.
2. **T58 done** (D-137 base model, server#119 stop-label scoring); the snake_case echo audit and Turkish guard recall are Gemini run 8 (G8-4, G8-5).
3. **T57 explain mode, server side** (template on the 1.5B model, prose on ≥ 4B/cloud, per-signal reference values with status/source).
4. **RAG into `/chat`** with citations; first a tune-only pass on Turkish→English doc retrieval and the `faults/unconfirmed` chunk ranking first (test split: en R@5 0.92, tr 0.42). Then T59 GBNF; T72 multi-turn cache measurement.
5. **Next decisions to execute:** T76 visibility split (inventory now, move with the user's approval); T75 edge deployment comparison when the Pi is on the desk; T74 upstream drafts (Kuksa/COVESA).
6. **Small, in parallel:** T69 multi-node SIL design from `docs/ideas/sil-inventory.md`, T73 option choice from `docs/ideas/parked-current.md` (A/B/C, needs the user).
7. **Before the boards arrive:** settle Q-008 (time sync).
8. **When the boards arrive:** T26 on-target verification, T16 listen-only capture, T73 parked-current measurement, first labelled rides.
9. **After real data:** threshold tuning (ALR-005 fires on most demo rides), T14, then T62-T64.
10. **User:** Android Studio AVD; T66 camera later; Pi power-on. Older items stay in `TASKS.md` (T5, T10-T13, T16, T17, T26, T28, T29, T34, T35).

## Blockers / pending decisions

- Q-040 (teacher model for Ride LLM training data) before T62. Q-038 before T13. Q-036, Q-035, Q-032, Q-031/Q-001 wait for hardware; Q-022/Q-023 (5)-(6) stay open by D-100; Q-009 blocks the hil-bench host.
- Every alert rule and threshold is PROVISIONAL and validated only on synthetic data (circular): real rides needed before tuning claims.

## Recent sessions
- 2026-11-27: Gemini run 6 reviewed (6 PRs + server#115): rider-note leak into LLM recent turns fixed, mark-count reconciliation, export warnings, 7 SIL-note fact fixes, D-107 import; 3 new AGENTS hard rules, AGENTS/GEMINI copies synced to all 12 repos; run 7 brief (#269) queued and started; CubeMX images merged (retransmission on, fault handlers → Error_Handler, no boot relay pulse).
- 2026-11-26/27: T6 `.ioc` + FW packages installed headless + both projects build; Kuksa replay verified on macOS (colima, linux-node#35); D-134..D-136; T74-T76; midterm form answers + FTR PDF (local/vize/); roadmap + cards T67-T73; Gemini run 3 and run 4 reviewed (held-out leakage, router whole-word matching + refusal guard, `did.` scoring, mobile queue races, RAG split contamination fixed); D-133; ~30 PRs merged.
- 2026-11-25/26 (nonstop run): server up locally with mock data; D-127..D-132 (model visible, symptom check, conversations/memory, in-ride alerts, UI redesign, explain mode, Ride LLM + ML↔LLM interaction); defs v0.32.0/v0.33.0 released; ~45 PRs merged across defs/server/mcp/mobile/analyzer/workspace; DeepSeek reviewed; two 5-hour usage limits hit.
- 2026-11-25: Redmi/intercom research; Pi plan; D-122 accounts + D-123 notifications (defs#187, server#90-#92, mobile#45); rename to "Sürüş Asistanı"; local E2E on the Mac.
- 2026-11-24 (night run): D-121 rider assistant: defs#185/#186 + v0.31.0 tag and repin of 8 repos + manifest, server#87/#88, linux-node#29, mobile#43/#44, conn#60.
