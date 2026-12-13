# TASKS — open task cards

> One card = one session. Only **open** work lives here; finished cards, their details and the old run lists are in `docs/history/tasks-done.md` (moved 2026-12-06). When a card is done, move its row there and update `STATUS.md` (`/handoff`). Status words: **ready**, **blocked: hardware**, **blocked: user**, **after <card>**.

## Ready for Claude (no blocker)

| # | Task | Status | Repo(s) |
|---|---|---|---|
| T84 | RAG for Turkish: extend the tr->en query dictionary (idioms, rider slang, fault similes), a Turkish-specific score floor, hybrid weight sweep on the tune split, an end-to-end answer + citation eval, more Turkish source passages | **partly done 2026-12-06** (mcp#52 dictionary; mcp#53 per-locale floor/weights, opt-in because tune/holdout improve but frozen test drops (n=36); defs#263); open: more Turkish questions + sources, end-to-end citation eval | mcp, server |
| T53 | GBNF grammar + few-shot examples in the stable prefix for tool choice; multilingual embedding intent router (small embedding model via llama-server `/embedding`) before the LLM | GBNF part **done** by T59 (server#125); open: embedding intent router before the LLM | vehicle-server |
| T52 | Router/phraser model split benchmark: tiny router (Qwen2.5-0.5B, Gemma 3 1B, Llama 3.2 1B) vs phraser (Qwen2.5-1.5B/3B, Gemma 3 4B, Qwen3 1.7B), measured with the T41 harness on the Mac (Pi when reachable) | after T42; **Qwen2.5-0.5B and 1.5B router measured 2026-11-29** (server#130 router endpoint, defs#243): the 0.5B router lowers tool accuracy and argument validity, the 1.5B router only adds a process, so `VEHICLE_LLM_ROUTER_URL` stays unset; still open: a split with a bigger phraser (Qwen3-4B or cloud), Gemma 3 1B / Llama 3.2 1B not measured | vehicle-server, linux-node, defs `docs/test-results/` |
| T76 | Repository visibility split (D-135): inventory what in the public repos is vehicle-specific or commercially sensitive (reverse-engineered CL250 CAN IDs and DIDs in `vehicle-defs/dbc/cl250.dbc` and `uds/vehicle_cl250.yaml`, the legacy `HondaCl250_Telemetry`, anything model- or customer-specific), design the split (a private per-vehicle pack consumed by the public codegen; the public repo keeps the generic catalog and a synthetic example vehicle), keep CI light in private repos (Free plan: 2,000 Actions minutes/month, no rulesets on private repos), then move with the user's approval. Note: content already public stays in clones and forks; history rewriting only on the user's explicit decision. Inventory done 2026-12-13 (`local/visibility-split/2026-12-13-inventory.md`: nothing public is reverse-engineered yet; recommendation B, private pack repo before the G1 capture) | waits for the user's two answers in that file | defs, all consumers, workspace |
| T74 | Upstream contributions (Kuksa / COVESA), drafts only until the user approves each submission (publishing is outward-facing): (1) COVESA VSS issue proposing a generic two-wheeler branch from our `Vehicle.Motorcycle` overlay — lean angle + quality/state, side stand, friction and mass estimates — after checking the current VSS release for existing equivalents and the CONTRIBUTING rules; platform-specific signals (node health, validity flags) and CL250 DIDs/CAN IDs stay out; (2) Kuksa docs/example: running databroker + kuksa-can-provider replay on macOS without CAN hardware (colima, `--dumpfile`, host-network note), verified in vehicle-linux-node#35; (3) a generic motorcycle example config for kuksa-can-provider (example DBC + mapping, no reverse-engineered OEM IDs). Thesis value: documented standard gap + proposal. (1) drafted 2026-12-13 (`local/upstream-drafts/covesa-vss-motorbike-profile.md`): VSS 6.1 already has `Vehicle.LeanAngle` (motorbike profile) and `Orientation.Roll`, so the issue only asks for profile alignment, a side stand and a quality pattern | (1) waits for the user to submit; (2), (3) open | linux-node, defs, workspace |
| T89 | CPU time and size budgets on the H743/G474: DWT cycle counters per task step (WCET vs budget, e.g. EKF 1 ms per 20 ms), FreeRTOS run-time stats, stack high-water marks, and a CI gate on flash/RAM per memory region from the map file; with T13b | rt-core side **done** (rt-core#108: DWT/WCET probes, run-time stats, stack marks, per-region size gate); safety-node side with the G474 | rt-core, safety-node |

## Hardware: next bench session (H743 on the desk, G474 ordered; the user programs both together)

| # | Task | Status | Repo(s) |
|---|---|---|---|
| T6 | Pin plans → decision: Claude pre-checks the H743 and G474 plans against the CubeMX `.ioc` the user exports for **each** board (NUCLEO-H743ZI MB1137 per D-147, NUCLEO-G474RE); writes the D-xxx draft | pre-check **done 2026-12-10** against the committed `.ioc` files (local `local/cubemx/t6-check-2026-12-10/report.md`): G474 clean; H743 clean except the 11 PROVISIONAL v0.2 pins (PE7/8/12/13/14, PF2/3/9/10/11/15) not in the `.ioc`; CubeMX CLI `config load` hung, CSVs parsed from the `.ioc` text. Open: user GUI check (clock tab, solder bridges), then the D-xxx draft | vehicle-defs |
| T13 | rt-core on the H743 (D-118): CubeMX red-zone image, FDCAN port, Renode, on-target budgets, Q-036 burst ADC; Q-038 backoff cap first | T13a **done** (rt-core#106: static FreeRTOS, DMA region + MPU; flashed, boot verified with openocd); T13b **done** (rt-core#107 FDCAN behind hal/; #108 supervised IWDG1 + DWT/WCET + size gate; #109 key-off glue behind hal/power_io, no caller yet; bench steps `tests/bench/fdcan_loopback.md` not yet run on the board). T13c slice 1 **done** (rt-core#111: supervised ekfTask/commsTask, key-off glue call site, tester latch). T13c slice 2 **done on the host** 2026-12-13 (rt-core#112 every unplanned reset counted, #113 derived-signal task + AXI SRAM, #114 ride log core; D-154, D-155; nothing of it has run on the board). Next: SDMMC1 card port + log task (then the image writes rides), real KL15/HOLD + IMU ports once PF2/PF3 are in the `.ioc`, reset cause and count on CAN/UDS (`/signal-change`, before the tester slice). safety-node side waits for the G474 | vehicle-rt-core |
| T90 | CAN transceivers on hand: 1x SN65HVD230 + 2x MCP2515/TJA1050 modules (user, 2026-12-03); the design needs 4 standalone 3.3 V transceivers (H743 FDCAN1 + FDCAN2, G474, ESP32) + 1 MCP2515 (Pi). Until more SN65HVD230 are bought: T13b uses FDCAN internal loopback (no transceiver), then H743 FDCAN2 + the one SN65HVD230 <-> Pi MCP2515 as a two-node bus. **Plan B (2026-12-10, vehicle-defs `docs/two-board-bringup-runbook.md` section 8):** SN65HVD230 modules cannot be found, so a PROVISIONAL no-purchase wired-AND H743 <-> G474 bench link (Schottky diodes + pull-up) and purchasable 3.3 V equivalents (TCAN330/334, TCAN1042V, TJA1051T/3, TJA1042T/3, MCP2562, ISO1050; TJA1050/MCP2551 are 5 V logic) | open (purchase: user) | rt-core, workspace |
| T26 | On-target verification layer (IWDG/WWDG, MPU, stack HWM, DWT WCET) on H743 + G474, QUALITY FW-1 | blocked: hardware | rt-core, safety-node |
| T73 | Parked (key-off) current budget: sleep modes of Pi 5, ESP32-S3, H743, G474 vs the CL250 battery; design review now, measurement when the boards arrive | design ready; measurement blocked: hardware | rt-core, conn, linux-node, defs |
| T54 | llama-server KV slot save/restore (`--slot-save-path`) for the system-prompt prefix after a Pi restart | parked: needs a Pi benchmark (marginal supply). Low gain: `cache_prompt` with `-np 1` already keeps the prefix while the server runs, so only the first answer after a restart would be faster. The answer cache is **done** (T81, server#147); speculative decoding with a draft model is recorded as not for the Pi (defs#250) | vehicle-linux-node |

## Hardware: later (capture, sensors, radar, adapters)

| # | Task | Status | Repo(s) |
|---|---|---|---|
| T16 | Q-001 listen-only capture → `/signal-change` promotion of the verified DIDs, Q-031 | blocked: hardware (G1) | conn, vehicle-defs |
| T10 | Analyzer A6 first run on a real SLCAN adapter; A7b real live source under D-077 | blocked: hardware | vehicle-analyzer |
| T12 | safety-node: own-IMU estimator (Q-022/Q-023 (5)-(6)) once the C1-IMU hardware exists; D-100 Layer 1 v2 | blocked: hardware | vehicle-safety-node |
| T17 | D-111 indicator input layer (merged safety-node#15) → blind-spot consumer once the radar exists, with the README consumer requirements and safety-reviewer | consumer blocked: hardware (radar) | vehicle-safety-node |
| T75 | Edge deployment manager comparison on the Raspberry Pi 5 (D-136): Docker Compose (today), Eclipse Kanto (container-management + update-manager), Podman with systemd Quadlets, and k3s as a heavier reference; run the same Kuksa databroker + kuksa-can-provider pair under each and report idle/peak RAM and CPU, startup time, the update flow (desired state, rollback, how it fits our signed OTA packages), and maintenance status (last release, commit activity, security fixes; Kanto's last release is v1.0.0 from 2024-06). Output: `docs/test-results/edge-deployment/` (measured) + a recommendation; the switch decision follows the report | blocked: hardware (Pi on the desk) | linux-node, defs |
| T8 | L3 live source Kuksa → vehicle-server over MQTT (D-109 provisional) | merged (server#70, linux-node#16); real-broker smoke test open (ISSUES E-31 (6)) | vehicle-linux-node, vehicle-server |

## Waiting on the user (decision, purchase or hands-on)

| # | Task | Status | Repo(s) |
|---|---|---|---|
| T94 | Visual check of T91 on a device and on the web build (`/app/`): intro, logo placement, fonts, contrast in sunlight | user: device + web check of the T91/T93 UI, plus the Redmi checks of T86 (bike live) and T87 (dispatcher, T1/T2 button tests) | mobile |
| T5 | Hardware Integration Atlas follow-ups: KiCad S1–S5 sheets from the figures (D-117, `models/kicad-lib/SCHEMATIC-README.md`) | S-sheets: user in KiCad; first open of the generated libraries is the format check | workspace `models/kicad-lib` |
| T9 | Fault catalog quality pass | J2012 part **done 2026-11-19** (defs#176: 12 leads confirmed, cited by section, confidence stays low). Honda numbers still need the CL250 service manual (user) | vehicle-defs `faults/` |
| T11 | hil-bench host (Q-009 schema) + the D-020 forbidden-request silence scenario (ISSUES C-9 (3)) | blocked: user (Q-009) | vehicle-hil-bench |
| T28 | BLE LESC passkey + bonding, per-device AP password + token, QUALITY CONN-2/3, MOB-4 | blocked: user (pairing method) | conn, mobile, defs |
| T29 | conn security tiers on a spare DevKit (no eFuse burns on the tester), QUALITY CONN-4 | blocked: user (spare board, IDF 5.x) | vehicle-connectivity-node |
| T34 | Mobile: file splits, fvm, release signing, cleartext policy, QUALITY MOB-1/2/3/5 | blocked: user (keystore, applicationId) | vehicle-mobile |
| T35 | ADR template fields + monorepo decision with revisit trigger, QUALITY ARCH-1/3 | blocked: user (monorepo yes/no) | vehicle-workspace, vehicle-defs |
| T66 | CV prototype with the user's DJI Osmo Action 4: (1) USB webcam mode on the Mac/Pi 5 — list formats (`v4l2-ctl --list-formats-ext`; third-party sources say 1080p30 MJPG), measure glass-to-glass latency with an on-screen stopwatch, USB power draw and heat over 30 min; (2) dataset protocol: 4K stabilised ride recordings synced to telemetry by a visible clap/flash marker, stored git-ignored under `local/` (never committed, D-033); (3) lane-keeping classic CV developed offline on the recordings; production camera stays Pi Camera Module 3 (procurement 3B) | user: "later, let's try it" | linux-node |
| T69 | Multi-node SIL design note: the rt-core host SIL (existing decision) plus a safety-node host build and the server on one virtual bus (`vcan` / in-process on macOS) to test the E2E platform-bus contract, own-IMU fallback and the alert flow end to end; placement needs the user (independent of Q-009) | user: placement | workspace, rt-core, safety-node |
| T88 | H743 signal-processing offload (proposal, needs the user's yes): ADXL345 vibration spectra (CMSIS-DSP FFT -> peak frequencies, RMS, order tracking) as features on the platform bus instead of raw data (D-044), burst battery ADC (Q-036), spark-timing RPM/misfire; keeps the Pi free for vision | proposal | rt-core, defs |

## After real ride data

| # | Task | Status | Repo(s) |
|---|---|---|---|
| T14 | D-083 ML stage 3 with real ride data | blocked: hardware (G1 capture) | vehicle-ml |
| T62 | Ride LLM stage 4: synthetic data pipeline with verifiers (templates + open-weight teacher by default; Q-040 decides any frontier role); contamination control vs the eval set | after T58; Q-040 | ml |
| T63 | Ride LLM stage 5: LoRA SFT (MLX on the Mac) → GGUF + adapter, quantisation comparison F16/Q8/Q5/Q4 on the harness, Pi latency | after T62 | ml, linux-node |
| T64 | Ride LLM stage 6: preference tuning (KTO/DPO) against invention and unsafe claims | after T63 | ml |
| T65 | ML ↔ LLM tools (D-132 item 1a): `get_anomalies`, subsystem drill-down, rider feedback → structured weak labels (consented) | after the D-083 stage 1 models exist; includes the live anomaly-model feed the mobile banner already shows (no server producer yet, left over from T93) | ml, mcp, server |

## Card details

### T5 — Atlas follow-ups
- **Done 2026-11-12:** 13 figures in `vehicle-defs/docs/img/hardware/`, `hardware-integration.md` §0 index, §3.5 connector/cable plan, §4.1 measurement sheet M1–M16, §4.2 Main Box layout (defs PR `claude/hw-atlas`).
- **Next (Claude):** procurement list v3.0: gland, Deutsch and cable counts from §3.5; a `SCHEMATIC-README` S1–S4 cross-reference to the figure numbers.
- **Next (user, Fusion):** draw S1 (Fig. 2), S2/S4 (Fig. 4, 7, 9, 10), S5 (Fig. 11) with the figure as the reference; fill M1–M16 on the bike.

### T6 — Pin plan to decision
- **Boards (D-118):** NUCLEO-H743ZI, MB1137 (rt-core, STM32H743ZIT6; not the ZI2, D-147) and NUCLEO-G474RE (safety-node, STM32G474RET6). Plans: `vehicle-defs/docs/h743-pin-plan.md` and `g474-pin-plan.md` (the old `h755-pin-plan.md` is retired).
- **Claude:** generate one `.ioc` per board with the CubeMX CLI (headless script mode, board loaded with `nomode`, pins, peripheral modes, DMA, toolchain CMake), export the pinout CSV and run the diff script (every planned pin and AF present, no pin assigned twice, no board-reserved pin reused). Work files live in git-ignored `local/cubemx/`. Where the CLI cannot set something, the `.ioc` text is edited and reloaded so CubeMX validates it.
- **User:** open each `.ioc` in the CubeMX GUI and confirm the pinout/conflict view and the Clock tab (no clock tree is invented by Claude; board defaults stay until the user sets it), plus the UM2407/UM2505 header and solder-bridge check. Firmware packages (STM32Cube_FW_H7, STM32Cube_FW_G4) come from Help > Manage embedded software packages if the CLI cannot install them.
- **Then:** user approval before the D-xxx is recorded; update Fig. 4, SCHEMATIC §7 and hardware-integration §10 item 10. The `.ioc` and the generated code may be committed to rt-core / safety-node before the boards arrive, marked "unverified on hardware" (user's wish); red zone, so `safety-reviewer` first for safety-node.


## Not tasks (recorded so they are not re-opened)
- D-057 intentionally unused. ML work paused until real ride data (user, 2026-11-04). vehicle-io-node retired (D-072). Meshy bike meshes stay local (licence unclear, D-033).
