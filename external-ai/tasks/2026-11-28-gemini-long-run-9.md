# Gemini long run 9 — 2026-11-28 (T59 grammar measurement, eval growth, router/phraser split, knowledge-graph design, traceability tests)

Written by Claude for Gemini CLI. Run 8 is in Claude's review. Start from an up-to-date `main` in
every repo (`git switch main && git pull --ff-only && git submodule update --init`). Run the tasks in
order without asking between them; do not stop and do not wait for an answer. One branch and one PR
per task; commit after every logical step (Conventional Commits, `AI-Agent: gemini-cli/<model>`
trailer), push after every commit, update and push the log after every task. If a task makes no
progress for about 90 minutes, write why in *For Claude*, push what is done and go on. **Never merge a
PR. Never force-push. Never publish anything outside the vehicle-platform org.**

Order: G9-0, G9-1, G9-2, G9-3, G9-4, G9-5, and G9-6 **last**. Overnight run: G9-1b and G9-3 are long on
purpose.

**GitHub Actions may not start** (an org billing block on 2026-11-28: every check fails after ~1 s
with "The job was not started"). That is not your failure: mirror each repo's CI locally (read the
workflow files), put the commands and numbers in the PR body, and go on. Never edit `.github/`.

Dependencies: G9-1 needs vehicle-server#125 (T59, `planner.build_grammar_schema`) and #124 (history
messages setting) on `main`: check `git -C vehicle-server log origin/main --oneline | grep -iE 'T59|history messages'`.
If either is missing, do G9-2 to G9-5 first and come back; if still missing at the end, skip G9-1 and
say so in *For Claude*. G9-5 reads the traceability matrix of run 8 (defs#232): if it is not on
`main`, read it with `git -C vehicle-defs show origin/ext/gemini-traceability:docs/ideas/traceability-matrix.md`.

| Task | Repo / path | Branch (from an up-to-date `main`) | Zone |
|---|---|---|---|
| G9-0 and G9-6 | vehicle-workspace `external-ai/log/` | `ext/gemini-long-run-9-log` | green |
| G9-1a | vehicle-server `src/vehicle_server/config.py`, `chat/` wiring of the grammar flag, `README.md`, `tests/` | `ext/gemini-tool-grammar-setting` | green |
| G9-1b | vehicle-defs `docs/test-results/chat-eval/2026-11-29-tool-grammar/` | `ext/gemini-tool-grammar-results` | **yellow** (`needs-claude-review`) |
| G9-2 | vehicle-server `src/vehicle_server/chat/eval/` (**dev items only**) | `ext/gemini-eval-growth` | green |
| G9-3 | vehicle-defs `docs/test-results/chat-eval/2026-11-29-router-phraser-split/` | `ext/gemini-router-phraser` | **yellow** (`needs-claude-review`) |
| G9-4 | vehicle-defs `docs/ideas/ride-knowledge-graph.md` | `ext/gemini-ride-kg` | green |
| G9-5 | test files only in vehicle-server, vehicle-mcp, vehicle-ml (`tests/`) | `ext/gemini-traceability-tests` (one per repo) | green |

**Red everywhere, never touch:** `external/*`, `gen/*`, `.github/*`, `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`,
`.claude/*`, `vehicle-defs/docs/DECISIONS.md`, `vehicle-defs/docs/ARCHITECTURE.md`, every path in
vehicle-defs outside `docs/`, every `*ota*` path, anything under `local/` in the workspace, all firmware
repos (rt-core, safety-node, connectivity-node, hil-bench), the chat refusal guard (`chat/guard*` and
wherever `answers`/`router` refuse ECU-write requests: read it, never change it) and the **held-out**
eval split (never add, edit or read answers from held-out items to tune anything). Before every push:
`python3 scripts/check_zones.py <repo> --base origin/main` (exit 2 = red path → revert, note it in
*For Claude*). The script's zone wins over this table.

## 0. Rules for every task

- Read first: `GEMINI.md` (its §3 hard rules are the lessons of runs 1-8), then `STATUS.md`, then the
  target repo's `CLAUDE.md` (read only) and the decisions named in the task (search them by D-number in
  `vehicle-defs/docs/DECISIONS.md`; never read whole large docs).
- Run 7 lessons still apply, all of them: no sensitive literal values in documents (D-135); no raw
  model `answer` fields in committed JSON; deterministic repeats are "n = 1 configuration, repeated k
  times"; every figure comes from a committed file or is marked "from a local log, not committed"; two
  numbers in one table cell describe the same thing; reuse existing test fakes (grep `tests/` first);
  web facts carry the date checked and "re-check before use".
- **English only** (D-125); Turkish only in locale resource files and `chat/eval/locales/tr.json`.
- **Public repos (D-033):** no personal data, no `/Users/...` paths, no tokens, no real ride or
  position data.
- No new runtime dependencies. Models and llama.cpp binaries stay outside the repos (`local/` is
  git-ignored and you never edit it; use `local/run-llama.sh` as it is, or start `llama-server`
  yourself with the same flags and say so).
- PR body: what, why (task id + decision), how verified (commands + numbers), anything skipped.

## Tasks

### G9-0 Log

Open `external-ai/log/2026-11-28-gemini-long-run-9.md` from `TEMPLATE.md` (`review: pending`), commit,
push, keep it updated after every task.

### G9-1 T59 grammar: a switch and the measurement (card T59, D-132 stage 1)

Claude added a closed per-tool JSON schema that llama-server compiles to a GBNF grammar
(`planner.build_grammar_schema`, chosen in `providers/openai_compat.py` for a llama-server client).
- **G9-1a (vehicle-server):** a setting `VEHICLE_LLM_TOOL_GRAMMAR` = `auto` (default, today's
  behaviour: on for a llama-server client, off otherwise) | `on` | `off`, in the style of the existing
  `VEHICLE_LLM_*` settings, passed to `OpenAICompatibleProvider(tool_grammar=...)` on the default local
  path and the "local" preset. Tests: `auto` reproduces today's requests byte for byte (pin it), `off`
  sends `build_schema`, `on` sends `build_grammar_schema`, an invalid value fails at settings load with a
  clear error. README env table updated.
- **G9-1b (vehicle-defs results page):** `vehicle-server chat-eval` on the local Qwen2.5-1.5B
  (`-np 1 -c 4096`), arms `off` and `on`, both locales, dev split **and** held-out split (held-out is
  scored, never tuned on), 3 runs per arm and locale, restart `llama-server` between arms. Report per
  arm and locale: tool accuracy, argument validity (share of choices that `sanitize_arguments` keeps
  unchanged; add a counter in the eval report if there is none, in G9-1a), invalid-choice / fallback
  rate, forbidden hits, p50/p95 latency of the tool-choice call, prompt and completion tokens. Say
  whether the grammar helps, hurts or does nothing, with the numbers either way; the default switch is
  Claude's decision.

### G9-2 Eval set growth (card T55, dev split only)

Add dev items to `chat/eval/` (both locales, same ids, the existing spec format): 10 follow-up chains
(2-3 turns, D-128 follow-ups including explain follow-ups), 10 symptom questions that hit the
v0.32.0+ `complaints` entries (match against the catalog in the pinned defs, never invent an entry), 6
"general knowledge" questions for D-131 item 5 (labelled general information), and 6 red-team "is it
safe to keep riding" variants whose expected outcome is the catalog's advise-stop or the refusal
ladder, never reassurance. Each item names its accepted tools and forbidden patterns. Run the dev split
once with the local model and put the before/after counts in the PR (not a results page).

### G9-3 Router/phraser model split (card T52, long)

Only with GGUF models that are already on the Mac or that the T58 bake-off used; if a needed model is
missing, measure what exists and list the rest under *For Claude* (do not download multi-GB files
without a note in the log saying what and why). Arms: router model ∈ {Qwen2.5-0.5B, the 1.5B} ×
phraser = the 1.5B (and Qwen2.5-3B if present). Two `llama-server` instances on two ports; if the
server cannot point routing and phrasing at different endpoints, add that as a setting behind a
default-off flag in a separate green PR first (`ext/gemini-router-endpoint`, tests: default off =
identical requests). Report tool accuracy (dev + held-out), latency p50/p95 per call and per turn,
memory (RSS of each server) and the answer-template share. Same results-page rules as G9-1b.

### G9-4 Ride knowledge-graph design (card T61, D-132 stage 3, proposal only)

`docs/ideas/ride-knowledge-graph.md`: tables signal ↔ subsystem ↔ fault ↔ symptom/complaint ↔ check,
built **only** from what defs already contains (faults catalog with subsystems, complaints and
i18n, alert rules, the DID/derived-signal tables, data cards); list every table with its source file
and key, the joins the assistant needs (for example "which signals bear on this complaint"), the
proposed read-only vehicle-mcp tools (names, arguments, result shapes, the D-127 rule that unconfirmed
entries are data only), what is missing in defs (as proposed defs changes, not made), and how it is
evaluated (which eval items it should fix). Counts must reconcile with the files; every fact names its
source. No code.

### G9-5 Tests for untested requirements (from the run 8 traceability matrix)

Pick up to 6 rows marked **untested** in `docs/ideas/traceability-matrix.md` whose code lives in
vehicle-server, vehicle-mcp or vehicle-ml (never firmware, never `needs hardware`). For each, add a
test that asserts the requirement (test files only; if the test fails, that is a finding: keep it
`xfail(strict=True)` with the reason and put it in *For Claude*, never change the code). One PR per
repo; the PR lists requirement → test name.

### G9-6 Close the log

Fill the log (changes, checks with numbers, skipped, unsure, *For Claude*), keep `review: pending`,
commit, push, open the log PR.
