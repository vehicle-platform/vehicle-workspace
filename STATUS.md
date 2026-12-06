# STATUS — session handoff

> Keep it short (≤60 lines). Updated by the `/handoff` skill. Three parts: where we are, what comes next, what waits on the user. "Recent sessions" keeps at most 5 one-line entries. Open task cards: `TASKS.md` (finished ones: `docs/history/tasks-done.md`). Decisions: `vehicle-defs/docs/DECISIONS-INDEX.md` (generated; lists the PROVISIONAL ones and the open questions).

**Phase:** 0, hardware bring-up + rider assistant. **Last updated:** 2026-12-06.
**Working mode (2026-12-06):** the user starts a second project in parallel and has less time. Claude keeps working in worktrees, merges its own green PRs, and collects everything that needs the user in "Waiting on you" below instead of asking one by one.

## Where we are

- **Repos:** 12 platform repos + `vehicle-workspace`, public (D-033). Decisions up to **D-153**, questions up to **Q-046**; many recent decisions are PROVISIONAL (Claude) and wait for a batch review (see the index).
- **Versions (manifest):** defs v0.35.0 (mobile on v0.36.0), server v0.9.0, mobile v0.6.0. Every alert rule and threshold is PROVISIONAL and validated on synthetic data only.
- **Firmware:** rt-core runs on the NUCLEO-H743ZI (MB1137, D-147): T13a (static FreeRTOS, DMA region + MPU) flashed and boot-verified; T13b slice 1 (FDCAN behind `hal/`, D-139 cap, bus monitoring) merged, bench steps `tests/bench/fdcan_loopback.md` not yet run on the board. safety-node waits for the NUCLEO-G474RE (ordered).
- **Rider assistant (server + mcp):** deterministic router, template-first answers (comparisons and fact plans too), output filter, streaming `/chat/stream`, answer cache, LLM circuit breaker, schema-checked tool arguments, defs knowledge graph (`get_related`), hybrid RAG with sources (Turkish floor opt-in), cloud routing with redaction (default off). Eval: dev 89-90 % vs frozen held-out 66 % en / 78 % tr, forbidden 0.
- **Mobile (Kanthaka):** cockpit theme, logo + intro, Garage/Logbook/Assistant, Signals screen (271 signals), riding mode, P1/P2 voice alerts, bike-live auto session and assistant dispatcher (both untested on the Redmi).
- **Pi 5:** server, mcp, llama and Kuksa (replay 31/31) run; the supply is marginal, so no Pi benchmarks (the 27 W supply is deferred by the user).
- **Learning hub:** local `learning/` (gitignored), 160 pages indexed in `learning/INDEX.md`; every new mechanism gets a page (night run 2026-12-06: server 12-16, mcp 08).
- **External tools:** no pending logs; Gemini runs 1-9 closed.

## Next up (Claude, in order)

1. **Bench session when the G474 arrives:** program H743 + G474 together: T6 pin-plan check for both boards (needs the CubeMX `.ioc` exports), flash both, FDCAN internal loopback on each, then the first platform-bus link H743 FDCAN2 ↔ G474 (needs SN65HVD230 modules, see the procurement list "Buy next"). Then the safety-node T13 wiring (`safety-reviewer` for every invariant-8 file).
2. **Until then (board-free):** T13b next slices on rt-core (watchdog from services/alive, key-off glue KL15/HOLD/0x121/0x122, T89 DWT/WCET + size gate).
3. **Assistant:** live-model eval of the new tools (KG, comparisons); T84 more Turkish questions + end-to-end citation eval; the held-out gap (T52/T53); T45 check.
4. **Docs findings from the learning pass:** D-113 item 2, D-037 0x19 sub-function limits (E-23), linux-node pin text v0.31.0 vs v0.35.0, HeartbeatLinux 0x085 sender (details: `learning/repos/*/QUESTIONS.md`).
5. **Learning pass leftovers:** rt-core 07-08, defs 10-13, conn + linux-node backbone, Hızlı Tur for 7 repos; publish the 66 unpublished pages.

## Waiting on you

- **Hardware:** CubeMX `.ioc` export of the H743 (T6); buy the P1 items of `vehicle-defs/docs/hardware-procurement-list.md` ("Buy next"); G474 arrival.
- **Device checks:** T94 UI on the phone and the web build; Redmi tests of bike live (T86) and the dispatcher button tests (T87); Pi check of the llama limits (systemd-analyze, real load).
- **Decisions:** batch review of the PROVISIONAL decisions (list in `DECISIONS-INDEX.md`); Q-046 cloud host (unblocks T85 fully); Q-041 BLE pairing (T28/T29); Q-008 time sync (you lean to (d) → (a) → (b)); T76 visibility split (moving needs your yes); T74 upstream drafts; T88 H743 DSP offload (yes/no); T69 SIL placement.
- **Other:** Renovate GitHub App; keystore + applicationId (T34); monorepo yes/no (T35); CL250 service manual numbers (T9); KiCad S-sheets (T5).

## Blockers

- G474 board (safety-node bring-up), CAN transceivers (platform-bus link), the G1 listen-only capture (T16, Q-001/Q-031) and real rides (threshold tuning, T14, T62-T64). Q-042 parked.

## Recent sessions
- 2026-12-06 (day): workspace tidy-up (TASKS split into open/archive, loose root docs into `docs/`, STATUS rewritten), generated decision index, procurement list v3.2.
- 2026-12-06 (night): assistant hardening T82, T81, T79, T61 (+ chat wiring), T83, T84 partial; 9 PRs merged, 6 learning pages; server v0.9.0.
- 2026-12-05: mobile T93 leftovers, opt-in save bug, defs v0.36.0, Signals screen + landscape, T80 streaming; 9 PRs.
- 2026-12-04 (later): T78 eval hardening, T13b slice 1 (two safety reviews), cockpit UI + Kanthaka brand, riding mode + voice alerts; 15 PRs.
- 2026-12-03/04: D-148..D-150, server routing/redaction/offline answers, mobile bike-live + dispatcher, 5 learning pages.
