# STATUS — session handoff

> Keep it short (≤60 lines). Updated by the `/handoff` skill. Three parts: where we are, what comes next, what waits on the user. "Recent sessions" keeps at most 5 one-line entries. Open task cards: `TASKS.md` (finished ones: `docs/history/tasks-done.md`). Decisions: `vehicle-defs/docs/DECISIONS-INDEX.md` (generated; lists the PROVISIONAL ones and the open questions).

**Phase:** 0, hardware bring-up + rider assistant. **Last updated:** 2026-12-16.
**Working mode (2026-12-06):** the user starts a second project in parallel and has less time. Claude keeps working in worktrees, merges its own green PRs, and collects everything that needs the user in "Waiting on you" below instead of asking one by one.

## Where we are

- **Repos:** 12 platform repos + `vehicle-workspace`, public (D-033). Decisions up to **D-155**, questions up to **Q-046**; many recent decisions are PROVISIONAL (Claude) and wait for a batch review (see the index).
- **Versions:** every consumer repo pins defs **v0.36.0** (2026-12-10 sync). Released and in the manifest: rt-core v0.14.0, conn v0.6.0, mcp v0.3.0, analyzer v0.4.0 (2026-12-10), server v0.9.0, mobile v0.6.0. Every alert rule and threshold is PROVISIONAL and validated on synthetic data only.
- **Firmware:** rt-core runs on the NUCLEO-H743ZI (MB1137, D-147): T13a (static FreeRTOS, DMA region + MPU) flashed and boot-verified; T13b done: slice 1 FDCAN behind `hal/` (#107), slice 2 supervised IWDG1 + DWT/WCET + run-time stats + size gate (#108, T89 rt-core side), slice 3 key-off glue behind `hal/power_io` (#109, two safety reviews; no caller yet, PF2/PF3 not in the `.ioc`); bench steps `tests/bench/fdcan_loopback.md` not yet run on the board. T13c: supervised tasks (#111), and since 2026-12-13 the unplanned-reset latch (#112), the derived-signal task in AXI SRAM (#113), the ride log core (#114), the card port on FatFs with power-cut tests (#115) and the SDMMC1 driver + log task behind the build option `RTCORE_LOG_CARD` (off; rt-core#117, safety review fixed 2 MAJOR): host-tested and linked, **not run on the board**, so the image writes no log yet. DID 0xFD04 `RESET_STATUS` is in defs (#269, merged); rt-core draft #116 waits for the tag. safety-node waits for the NUCLEO-G474RE (ordered).
- **Rider assistant (server + mcp):** deterministic router, template-first answers (comparisons and fact plans too), output filter, streaming `/chat/stream`, answer cache, LLM circuit breaker, schema-checked tool arguments, defs knowledge graph (`get_related`), hybrid RAG with sources (Turkish floor opt-in), cloud routing with redaction (default off). Eval: dev 89-90 % vs frozen held-out 66 % en / 78 % tr, forbidden 0.
- **Mobile (Kanthaka):** cockpit theme, logo + intro, Garage/Logbook/Assistant, Signals screen (271 signals), riding mode, P1/P2 voice alerts, bike-live auto session and assistant dispatcher (both untested on the Redmi).
- **Pi 5:** server, mcp, llama and Kuksa (replay 31/31) run; the supply is marginal, so no Pi benchmarks (the 27 W supply is deferred by the user).
- **Learning hub:** local `learning/` (gitignored), indexed in `learning/INDEX.md` (#157-#160 added 2026-12-13: reset latch, derived task + AXI SRAM, ride log, no-dead-end ladder). Rule: every landed mechanism or process gets a page in the same session (CLAUDE.md item 4, `/handoff` step 5, workspace#314).
- **External tools:** no pending logs; Gemini runs 1-9 closed.
- **T88 (2026-12-16):** vibration, spark and charging-ripple features on the H743 (D-156 PROVISIONAL): defs frames 0x400-0x404 (defs#275, untagged), rt-core pure FFT/vib/spark cores (#118) and the ADXL345 SPI driver + vibTask behind `RTCORE_VIB` (off, #119, safety review: no blocker, MAJOR SPI mode-3 fixed). Not run on a board; spark capture is a stub until TIM4 is set in the `.ioc`; no CAN sender until the defs tag. BLE pairing provisionally decided (D-157), so T28 is unblocked. T53 embedding router merged opt-in and off (server#154, defs#276: dev neutral, held-out +2 en / -2 tr, 9 ms).

## Next up (Claude, in order)

1. **Bench session when the G474 arrives:** follow `vehicle-defs/docs/two-board-bringup-runbook.md` (defs#267): flash both, FDCAN internal loopback on each, then the first platform-bus link H743 FDCAN2 ↔ G474 (no SN65HVD230 modules available: plan B wired-AND bench link, runbook section 8, T90). T6 pre-check done 2026-12-10 (local `local/cubemx/t6-check-2026-12-10/report.md`: G474 clean; H743 clean except the 11 PROVISIONAL v0.2 pins not yet in the `.ioc`). Then the safety-node T13 wiring (`safety-reviewer` for every invariant-8 file).
2. **Until then (board-free):** rt-core #116 (DID 0xFD04) once defs v0.37.0 is tagged; RLG converter in vehicle-server (moves the D-154 format into defs first); D-028 overlay → VSS 6.1 (`Vehicle.Orientation.Roll` replaces our lean angle path; local draft `local/upstream-drafts/covesa-vss-motorbike-profile.md`). Real KL15/HOLD and IMU ports need PF2/PF3 in the `.ioc` (user GUI). T89 safety-node side with the G474.
3. **Assistant:** live-model eval of the new tools (KG, comparisons); T84 more Turkish questions + end-to-end citation eval; the held-out gap (T52/T53). T45 and T85 are closed.
4. **Docs findings from the learning pass:** D-113 item 2 (REQ ids in consumer test names + CI grep, with the next touch of each CI; audit 2026-12-13: all 25 test references in `requirements/` point at existing tests). Done 2026-12-13: D-037 sub-functions (defs#268), pin text (linux-node#45, conn#73). 0x085 sender: ISSUES E-32.
5. **Learning pass leftovers:** rt-core 07-08, defs 10-13, conn + linux-node backbone, Hızlı Tur for 7 repos; publish the 73 unpublished pages.

## Waiting on you

- **Release tag:** vehicle-defs v0.37.0 (DID 0xFD04 defs#269 + T88 frames 0x400-0x404 defs#275); rt-core draft #116 and the T88 CAN sender wait for it.
- **T88 follow-ups:** approve VSS paths for the new frames (D-004; proposal `Vehicle.Motorcycle.Vibration.*`, `.Ignition.*`, `.Charging.*` in D-156 item 5); CubeMX GUI: TIM4 CH1 prescaler + interrupt for the spark clip, PF9/PF10 ADXL345 data-ready, SPI1 8-bit mode 3 with keep-IO-state (`vehicle-rt-core/tests/bench/vibration_spark.md`).
- **Bench (H743, no G474 needed):** ride log card, `vehicle-rt-core/tests/bench/ride_log_card.md` (build with `-DRTCORE_LOG_CARD=ON`, microSD on the NUCLEO's SDMMC1 pins).
- **Disk:** the Mac was full on 2026-12-10 (49 merged worktrees removed, ~5 GB free); `~/Library/Caches` 8 GB, `~/.cache` 4 GB and `local/models` 5.5 GB are your call.
- **Hardware:** CubeMX GUI check of both `.ioc` files (runbook prerequisites); 3.3 V CAN transceivers from the plan B list (T90); buy the P1 items of `vehicle-defs/docs/hardware-procurement-list.md` ("Buy next"); G474 arrival.
- **Device checks:** T94 UI on the phone and the web build; Redmi tests of bike live (T86) and the dispatcher button tests (T87); Pi check of the llama limits (systemd-analyze, real load).
- **Decisions:** batch review of the PROVISIONAL decisions (list in `DECISIONS-INDEX.md`), newest first D-156 (T88 features on the H743), D-157 (BLE pairing: Just Works in a physical pairing window), D-154 (ride log) and D-155 (one unplanned reset drops the QM tasks until the next power cycle); may the Pi send its heartbeat 0x085 (E-32); Q-046 cloud host (unblocks T85 fully); Q-041 BLE pairing (T28/T29); Q-008 time sync (you lean to (d) → (a) → (b)); T76 visibility split: inventory `local/visibility-split/2026-12-13-inventory.md` (nothing public is reverse-engineered today; recommendation: private `vehicle-pack-cl250` before the G1 capture; 2 questions at the end); T74: VSS already has `Vehicle.LeanAngle` (motorbike profile) and `Orientation.Roll` (6.1), so the draft is a small issue (side stand, align the profile), `local/upstream-drafts/`, submit under your name if you agree; T88 H743 DSP offload (yes/no); T69 SIL placement.
- **Other:** Renovate GitHub App; keystore + applicationId (T34); monorepo yes/no (T35); CL250 service manual numbers (T9); KiCad S-sheets (T5).

## Blockers

- G474 board (safety-node bring-up), CAN transceivers (plan B bench link until bought, T90), the G1 listen-only capture (T16, Q-001/Q-031) and real rides (threshold tuning, T14, T62-T64). Q-042 parked.

## Recent sessions
- 2026-12-16: T88 slices 1-2 (defs#275 D-156/D-157, rt-core#118 FFT/vib/spark cores, #119 ADXL345 driver + vibTask, safety review fixed), T53 embedding router opt-in (server#154, defs#276); Duet session was on another project, work ran in subagents.
- 2026-12-13: T13c slice 2 (rt-core#112-#115 + SDMMC1 driver/log task #117; D-154, D-155 in defs#268; DID 0xFD04 defs#269, D-154 status defs#270, VSS motorbike-profile correction defs#271), T45 closed (server#153), T85 closed, pin texts, T74/T76 drafts, learning pages #157-#163.
- 2026-12-11: T13c slice 1 (rt-core#111, two safety reviews), learning-artifact rule into CLAUDE.md + `/handoff` (workspace#314), learning pages #152-#156, release tags v0.14.0/v0.6.0/v0.3.0/v0.4.0 + manifest#312, Mac caches cleared (14 GB free).
- 2026-12-10: review + sync: analyzer osv fixes (#92), T13b slice 3 key-off glue (rt-core#109), all consumers on defs v0.36.0, release prep rt-core v0.14.0 / conn v0.6.0 / mcp v0.3.0 / analyzer v0.4.0, bench runbook + CAN plan B (defs#267), T6 pre-check; 13 PRs.
- 2026-12-06 (day): workspace tidy-up (TASKS split into open/archive, loose root docs into `docs/`, STATUS rewritten), generated decision index, procurement list v3.2.
