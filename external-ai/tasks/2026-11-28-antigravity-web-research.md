# Antigravity task — 2026-11-28: explain mode with cited web research (D-131 item 4, card T57)

Written by Claude for an Antigravity agent session (Claude model). You are an AI tool **other than
Claude Code**, so the external-AI rules apply to you exactly as to Gemini (D-071).

## Before you start

1. Read `AGENTS.md` in the workspace root (all of it: zones, hard rules §3, workflow §4, log §5).
   Then `STATUS.md`, then `vehicle-server/CLAUDE.md` (read only) and decisions D-121, D-124, D-131 and
   D-076 (search them by number in `vehicle-defs/docs/DECISIONS.md`; never read the whole file).
2. Work in `vehicle-server` on branch `ext/antigravity-web-research` from an up-to-date `main`
   (`git switch main && git pull --ff-only && git submodule update --init`). If the root checkout is on
   another `ext/*` branch (Gemini may be working there), do **not** switch it: use
   `git worktree add .claude/worktrees/antigravity-web-research -b ext/antigravity-web-research origin/main`
   inside `vehicle-server` and work there.
3. Every commit: Conventional Commits + trailer `AI-Agent: antigravity/<model id>`. Push after every
   commit. Never merge, never force-push, never publish outside the vehicle-platform org.
4. Log: `external-ai/log/2026-11-28-antigravity-web-research.md` in the workspace from `TEMPLATE.md`,
   `review: pending`, on branch `ext/antigravity-web-research-log`, PR at the end.
5. Before every push: `python3 scripts/check_zones.py vehicle-server --base origin/main` from the
   workspace root. Exit 2 = red path: revert it and note it in *For Claude*. Yellow = add
   `needs-claude-review` to the PR.

GitHub Actions may not start (org billing block on 2026-11-28). Mirror `vehicle-server` CI locally:
`uv sync --all-extras`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src`,
`uv run pytest -m "not fuzz"` (and the `fuzz` marker with `HYPOTHESIS_PROFILE=ci` if you touch an HTTP
route). Put the commands and numbers in the PR body.

## The task (D-131 item 4)

When the user's provider is **Anthropic** (D-124) and the user has turned on a new **web research**
consent, the explain-mode answer (`chat/explain.py`, the `explain_context` path in `chat/service.py`)
may use Anthropic's built-in server-side web search tool and must cite its sources (title + URL).

Required behaviour, each with tests (fake Anthropic client; reuse the existing fakes in
`tests/test_assistant.py`, do not write a third copy):
1. **Consent, off by default:** a per-user boolean in `llm_settings.py` (`user_llm_settings`, with a
   migration for existing rows = off) exposed through `assistant_api.py` (`GET/PUT` of the provider
   settings; user tokens only, the same validation style as the existing fields). Off, or any provider
   other than Anthropic, or the local model = today's behaviour, byte-identical requests (pin it).
2. **The query** sent to search contains only the rider's question and the reading (value + unit +
   signal label) from the `explain_context` result. Never a position, a ride/session id, a device id,
   a user name, memory facts or rider notes. Enforce it in code (build the query from an allow-list of
   fields), and test it with a result that carries all of those.
3. **Citations:** the answer ends with the sources the model used (title + URL, at most 3, from the
   tool's result blocks, never URLs the model typed itself). No citation = no web claims: fall back to
   the existing explain answer.
4. **Guards stay:** the number guard (`numbers.py`) is extended so that a number in the answer must
   come from the `explain_context` result **or** from a cited source's returned text; the never-
   reassure filter, the catalog `advise_stop` sentence and the D-121 refusal ladder are unchanged. A
   question that asks how to write, clear, reset or reprogram the ECU never reaches web search.
5. **Limits:** at most 2 searches per answer (the tool's `max_uses`), a timeout, and an error/refusal
   from search falls back to the existing explain answer with a logged reason (no secrets in logs).
6. **Docs:** README "Assistant providers" gets the setting, what leaves the server, and that it is off
   by default.

Verify the Anthropic web search tool's current name/version, request and response block format in
Anthropic's official API docs (docs.anthropic.com / platform.claude.com) and write the date you checked
in the code comment and the PR ("re-check before use"). Use the official `anthropic` SDK already in the
`chat` extra; no new dependency.

## Out of scope (do not do)

Gemini search grounding (no Gemini provider exists), SearxNG, any web search on the local path, mobile
UI for the toggle (note it in *For Claude*), changes to `chat/guard*`, `external/`, `.github/`,
`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`.

## Done when

One PR in vehicle-server (+ the log PR), local CI green with numbers, every item above tested, and the
log's *For Claude* lists anything you were unsure about (especially the query allow-list and the
number-guard extension).
