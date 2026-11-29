---
date: 2026-11-29
tool: opencode/deepseek-v4.1-flash-free
topic: readme-audit
repos: [vehicle-workspace, vehicle-server, vehicle-mobile, vehicle-analyzer, vehicle-ml, vehicle-rt-core, vehicle-connectivity-node, vehicle-hil-bench, vehicle-linux-node, vehicle-mcp]
branches:
  - vehicle-workspace:ext/deepseek-readme-audit-log
  - vehicle-workspace:ext/deepseek-readme-audit
  - vehicle-server:ext/deepseek-readme-audit
  - vehicle-mobile:ext/deepseek-readme-audit
  - vehicle-analyzer:ext/deepseek-readme-audit
  - vehicle-ml:ext/deepseek-readme-audit
  - vehicle-rt-core:ext/deepseek-readme-audit
  - vehicle-connectivity-node:ext/deepseek-readme-audit
  - vehicle-hil-bench:ext/deepseek-readme-audit
  - vehicle-linux-node:ext/deepseek-readme-audit
  - vehicle-mcp:ext/deepseek-readme-audit
prs:
  - https://github.com/vehicle-platform/vehicle-rt-core/pull/103
  - https://github.com/vehicle-platform/vehicle-connectivity-node/pull/68
  - https://github.com/vehicle-platform/vehicle-mcp/pull/50
  - https://github.com/vehicle-platform/vehicle-server/pull/134
zone: yellow
review: done 2026-11-29 (audit finished by a Claude subagent after the DeepSeek limit; PRs rt-core#103, conn#68, mcp#50, server#134 and workspace#290 merged, 5 repos clean)
---

# README truth audit

## Goal
Audit `README.md` (and `external-ai/README.md` in the workspace) in ten repos for paths that no longer
exist, wrong build/test/run commands and stale terms, per `external-ai/tasks/2026-11-29-deepseek-readme-audit.md`.
Fix only what is plainly wrong; no reformatting, no new sections.

## Changes
- vehicle-workspace: no README change (`README.md` is clean; `external-ai/README.md` is red, its findings are under *For Claude*).
- vehicle-server: no README change (all named paths exist, all CLI help commands and the test suite pass).
- vehicle-mobile: no README change (all named paths exist, submodule v0.31.0, `tool/l10n_merge.py` exits 0 with no diff).
- vehicle-analyzer: no README change (all named paths exist, submodule v0.31.0, `npm test` 485 passed, build OK).
- vehicle-ml: no README change (all named paths exist, submodule v0.33.0, 285 tests pass, ruff clean, CLI help exits 0).
- vehicle-rt-core: `README.md` fixed (stale "once the board is chosen" wording; CubeMX image exists in `cubemx/` but is not wired into the root build).
- vehicle-connectivity-node: `README.md` fixed (tester handover wording; RX queue is 64 frames in every build since D-080).
- vehicle-hil-bench: no README change (the repo is an explicit skeleton; the named `simulator/`, `host/`, `scenarios/`, `vehicles/cl250/` are the planned layout, and `ARCHITECTURE.md` §9 exists).
- vehicle-linux-node: no README change (all named paths and console scripts exist, submodule v0.35.0, the replay command reproduces the documented values).
- vehicle-mcp: `README.md` fixed by Claude (the DeepSeek session ended before this repo): `get_ride_marks` row added, tool count 14 -> 15, spec budget numbers (about 4.2k, test budget 4342), `ride_marks()` in the HistorySource list. PR #50.
- vehicle-server: Claude replaced the stale `dataset.py` line-number pointer with `session_windows()`. PR #134.

## Result

### vehicle-workspace (`README.md`)
Every path exists (`manifest.yaml`, `setup.sh`, `CLAUDE.md`, `STATUS.md`, `.claude/agents/`,
`.claude/skills/`, `AGENTS.md`, `GEMINI.md`, `external-ai/`, `external-ai/README.md`); "12 platform
repos" matches the org; the `setup.sh` description (yq requirement, stop on git error) matches the
script. Stale-term grep: no hits. No change made.

### vehicle-server
Every file/directory named in `README.md` exists (`src/vehicle_server/{chat,derived,alerts}/`,
`marks_export.py`, `rider_text.py`, `bringup.py`, `deploy/{Caddyfile,device-tokens.example,mosquitto/}`,
`docs/mqtt-live.md`, `tests/fixtures/{v2,v3,v4,v4_gps,v4_vsig}_session`, `tests/golden/MANIFEST.sha256`,
`chat/eval/spec.json`, `chat/eval/locales/{en,tr}.json`, `locales/{en,tr}.json`, and the defs files
`faults/catalog.yaml`, `vehicle/cl250_constants.yaml`, `ble/ble_schema.json`,
`docs/hardware-integration.md`). The submodule pin stated in the README (v0.33.0) matches
`external/vehicle-defs` (`git describe` = v0.33.0), and the golden manifest says `defs v0.33.0`.
Stale-term grep: no hits. No change made.
- `uv sync --locked --all-extras`, `uv run pytest` (2648 passed), `uv run ruff check .`,
  `uv run ruff format --check .` (198 files already formatted): pass.
- `uv run vehicle-server --help` and every CLI group/subcommand named in the README
  (`import`, `notify rebuild`, `report`, `bringup`, `list`, `derive`, `export`, `marks export`,
  `serve`, `mqtt-render`, `secret init`, `chat-eval`, `vehicle add|bind|claim-code|list`,
  `user list|reset-password|set-llm`, `golden`): help exits 0.
- `uv run python -m tests.make_demo_session --out /tmp/ds-demo --zip`: exit 0, wrote the zip.
- Not run: `docker compose` commands, `serve`/`chat-eval` against a live server, `llama-server`,
  `pip install vehicle-mcp`, `uv sync --extra mdf4` (hardware/service/network).

### vehicle-mobile
Every file/directory named in `README.md` exists (all `lib/` paths, `tool/l10n_merge.py`, `test/`,
`l10n.yaml`, `l10n/`, `docs/`, `.github/workflows/`); the submodule pin v0.31.0 matches
`external/vehicle-defs`. Stale-term grep: no hits. No change made.
- `git submodule update --init`: OK (v0.31.0).
- `python3 tool/l10n_merge.py`: exit 0, no diff.
- Not run: `flutter pub get`, `flutter analyze`, `flutter test`, `flutter build apk` — Flutter SDK
  is not installed on this host.

### vehicle-analyzer
Every file/directory named in `README.md` exists; the submodule pin v0.31.0 matches
`external/vehicle-defs`. Stale-term grep: no hits. No change made.
- `git submodule update --init`, `npm ci`, `npm test` (67 files / 485 tests passed), `npm run build`:
  pass (Vite chunk-size warning only).

### vehicle-ml
Every file/directory named in `README.md` exists (`configs/physics_cl250.toml`,
`src/vehicle_ml/{physics/{cooling,charging,gearing,rls,config},baseline,defs,data/naming}.py`,
`src/vehicle_ml/ride_llm/{bakeoff/{models.json,...},eval/heldout}`, `external/vehicle-defs/gen/python`);
the submodule pin v0.33.0 matches `external/vehicle-defs`. Stale-term grep: no hits. No change made.
- `uv sync`, `uv run pytest` (285 passed), `uv run ruff check .`: pass.
- `uv run vehicle-ml --help`, `dataset --help`, `evaluate --help`, `marks --help` and
  `uv run python -m vehicle_ml.ride_llm.bakeoff --help|verify --help|list-models`: exit 0
  (`list-models` prints the registry without network).
- Not run: `dataset`/`evaluate` against real session data, model downloads and `verify` with real
  weights (no data dir / multi-GB downloads).

### vehicle-rt-core
Named paths exist (`src/hal/{can_port.h,hal_time.h,host/}`, `src/services/`, `src/features/uds/`,
`src/app/host/`, `tests/host/`, `cmake/`, `external/vehicle-defs/gen/c/rt_core`); the submodule pin
v0.35.0 matches `external/vehicle-defs`; presets `host-tests` and `target-m7-debug` exist and the
`ARM_TOOLCHAIN_DIR` cache variable is honoured. Stale-term grep: no hits. Fixed: the layout said
`stm32/ once the board is chosen` and the build section said the CubeMX project, startup code and
linker script "are added once the board is chosen"; the board is chosen (NUCLEO-H743ZI2, D-118) and
`cubemx/` holds the project image (startup, linker script, clock and MPU init), compiling standalone
but not part of the root build (T13). README now says the image exists and is not wired in, and that
`src/hal/stm32/` does not exist yet.
- `cmake --preset host-tests && cmake --build --preset host-tests && ctest --preset host-tests`:
  58/58 passed.
- Not run: `target-m7-debug` (no `arm-none-eabi-gcc` on this host); cppcheck/`host-tsan` (README-only
  change, no code touched).

### vehicle-connectivity-node
Every module, path and env named in `README.md` exists (`src/HondaCANModule*`, `src/DiscoveryScan.h`,
`src/TesterLatch.h`, `src/CanCapture*`, `src/hal/Twai*`, `src/hal/CanRxQueue.h`,
`src/RiderInputCore.h`, `src/TesterStatsTracker.h`, `scripts/native_tests.sh`,
`platformio_local.ini.example`, `sdkconfig.defaults` with the TWAI listen-only errata fix,
`external/vehicle-defs/gen/c/conn/ble_schema.h`; envs `esp32-s3-devkitc-1`, `-mock`, `-listen-only`,
`-probe`, `native`; submodule v0.31.0). The cppcheck command in the README is byte-for-byte the CI
command. Stale-term grep: no hits. Fixed: "Until `vehicle-rt-core` exists" (rt-core exists now; the
node stays the temporary tester until rt-core takes over, D-021/D-023) and "32 in the other builds"
for the RX queue (D-080 made it 64 in every build; `src/hal/CanRxQueue.h` has no 32 branch).
- `scripts/native_tests.sh`: all native suites pass.
- cppcheck 2.22.0 with the README/CI flags: 21/21 files, no findings.
- Not run: `pio run -e esp32-s3-devkitc-1-mock` and `pio test -e native` (PlatformIO not installed
  on this host); `pio run` for the other envs (same reason).

### vehicle-hil-bench
`README.md` says "skeleton, no code yet"; the repo holds only the docs, license and shared Claude
files. The `simulator/`, `host/`, `scenarios/` and `vehicles/cl250/` bullets are the planned layout,
not existing paths, and the status line makes that explicit; `vehicle-defs/docs/ARCHITECTURE.md` §9
("Repo setup order") exists. Stale-term grep: no hits. No change made, no PR.
- No checks: no build system or tests exist yet.

### vehicle-linux-node
Every path, console script and extra named in `README.md` exists (`deploy/install.sh`,
`deploy/README.md`, `deploy/systemd/`, `docker-compose.yml`, `docker-compose.replay.yml`,
`vehicle-linux-node-replay`, `-ldw` (extra `ldw`), `-blackbox` (extra `kuksa`), `-nodehealth`
(extra `kuksa`); submodule v0.35.0; `dbc/platform.dbc`, `gen/vss/vss_dbc.json`). Stale-term grep:
no hits. No change made.
- `uv sync --locked`: OK. `uv run vehicle-linux-node-replay /tmp/ln-replay`: writes
  `platform_replay.log` and `expected.json`; `Vehicle.Speed` = 94.35 and
  `Vehicle.Powertrain.CombustionEngine.Speed` = 6062, matching the README.
- `uv run ruff check .`, `uv run ruff format --check .` (55 files), `uv run pytest` (173 passed,
  3 skipped): pass.
- Not run: the colima/Docker replay stack and the container read-back (no Docker/colima on this
  host); `--extra kuksa` install (network, not needed for the replay command).

## Checks
- vehicle-server: `uv sync --locked --all-extras` OK; `uv run pytest` 2648 passed; `ruff check .` OK;
  `ruff format --check .` 198 files; CLI helps exit 0; `make_demo_session` exit 0.
- vehicle-mobile: submodule v0.31.0; `tool/l10n_merge.py` exit 0; Flutter checks not run (SDK absent).
- vehicle-analyzer: `npm ci` OK; `npm test` 485 passed; `npm run build` OK.
- vehicle-ml: `uv sync` OK; `uv run pytest` 285 passed; `uv run ruff check .` OK; CLI helps and
  `list-models` exit 0.
- vehicle-rt-core: host-tests configure/build/ctest 58/58 passed.
- vehicle-connectivity-node: `scripts/native_tests.sh` all suites pass; cppcheck 2.22.0 clean.

## Unsure about
- `vehicle-mcp/README.md`: `VEHICLE_MCP_RAG_DATA_ONLY_WEIGHT` exists in `knowledge/settings.py` but is not in the env table; left as is.

## For Claude
- `vehicle-workspace/external-ai/README.md:26` (red zone): "the workspace `.gitignore` ignores the 11
  repos (`/vehicle-*/`)" — the org has 12 platform repos and `/vehicle-*/` matches all 12; count is stale.
- `vehicle-workspace/external-ai/README.md:38` (red zone): "Keep for Claude" lists `io-node`, which is
  retired by D-072 (still red in zones.json, so not plainly wrong; wording check only).
- `vehicle-server/README.md:444`: "`vehicle-defs/docs/test-results/chat-eval/`" exists on defs main but
  not in the pinned v0.33.0 submodule (only `docs/test-results/README.md` and `llm-bench` at that tag);
  left as is because it names the defs repo, not the submodule copy.

## Claude review
Audit continued and finished by a Claude subagent after DeepSeek's usage limit ended (2026-11-29).
DeepSeek's rt-core (#103) and connectivity-node (#68) edits were reviewed against `cubemx/README.md`,
`src/hal/CanRxQueue.h` and D-080: correct, unchanged. No-change results for mobile, analyzer, ml,
hil-bench, linux-node and workspace `README.md` were accepted from DeepSeek's recorded checks.

| Repo | PR | Fixes | Left for Claude |
|---|---|---|---|
| vehicle-workspace | clean | 0 | 2 (red `external-ai/README.md`: "11 repos" -> 12 at line 26; `io-node` wording at line 38) |
| vehicle-server | #134 | 1 | 1 (`docs/test-results/chat-eval/` not in the pinned defs tag) |
| vehicle-mobile | clean | 0 | 0 |
| vehicle-analyzer | clean | 0 | 0 |
| vehicle-ml | clean | 0 | 0 |
| vehicle-rt-core | #103 | 1 | 0 |
| vehicle-connectivity-node | #68 | 2 | 0 |
| vehicle-hil-bench | clean | 0 | 0 |
| vehicle-linux-node | clean | 0 | 0 |
| vehicle-mcp | #50 | 4 | 1 (undocumented DATA_ONLY_WEIGHT env) |
