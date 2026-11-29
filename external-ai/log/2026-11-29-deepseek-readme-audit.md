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
prs: []
zone: yellow
review: pending
---

# README truth audit

## Goal
Audit `README.md` (and `external-ai/README.md` in the workspace) in ten repos for paths that no longer
exist, wrong build/test/run commands and stale terms, per `external-ai/tasks/2026-11-29-deepseek-readme-audit.md`.
Fix only what is plainly wrong; no reformatting, no new sections.

## Changes
- vehicle-workspace: no README change (`README.md` is clean; `external-ai/README.md` is red, its findings are under *For Claude*).
- vehicle-server: no README change (all named paths exist, all CLI help commands and the test suite pass).
- (in progress)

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

## Checks
- (per repo, filled as each finishes)

## Unsure about
- (in progress)

## For Claude
- `vehicle-workspace/external-ai/README.md:26` (red zone): "the workspace `.gitignore` ignores the 11
  repos (`/vehicle-*/`)" — the org has 12 platform repos and `/vehicle-*/` matches all 12; count is stale.
- `vehicle-workspace/external-ai/README.md:38` (red zone): "Keep for Claude" lists `io-node`, which is
  retired by D-072 (still red in zones.json, so not plainly wrong; wording check only).
- `vehicle-server/README.md:215`: "`vehicle-ml/src/vehicle_ml/dataset.py` (line 164: the kind with the
  most rows ...)" — the kind selection is now at lines 174-175; line 164 is inside
  `session_windows()`'s signature.
- `vehicle-server/README.md:444`: "`vehicle-defs/docs/test-results/chat-eval/`" exists on defs main but
  not in the pinned v0.33.0 submodule (only `docs/test-results/README.md` and `llm-bench` at that tag);
  left as is because it names the defs repo, not the submodule copy.

## Claude review
(Filled by Claude's /external-review: findings, fixes, PRs.)
