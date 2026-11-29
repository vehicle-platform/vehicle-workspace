# DeepSeek task — README truth audit (2026-11-29)

Written by Claude for DeepSeek (aider / opencode). Small, mechanical, low risk. Start from an
up-to-date `main` in every repo (`git switch main && git pull --ff-only && git submodule update --init`)
and work **in a git worktree per repo** (`git -C <repo> worktree add .claude/worktrees/<topic> -b ext/deepseek-<topic> origin/main`),
never in the root checkouts: Gemini works in them. One branch and one PR per repo. Commit after every
logical step (Conventional Commits, `AI-Agent: deepseek/<model>` trailer), push after every commit.
**Never merge a PR. Never force-push. Never publish anything outside the vehicle-platform org.**
Read `AGENTS.md` first (its section 3 hard rules), then `STATUS.md`, then the target repo's `CLAUDE.md`
(read only).

## Why

The user is about to study the repos and their code structure from the READMEs. Any README that names a
file, command, directory or component that no longer exists wastes their time. This task finds and fixes
those, nothing more.

## Scope

| Repo | README zone | Branch |
|---|---|---|
| vehicle-workspace (`README.md`, `external-ai/README.md`) | yellow | `ext/deepseek-readme-audit` |
| vehicle-server, vehicle-mobile, vehicle-analyzer, vehicle-ml | green | `ext/deepseek-readme-audit` |
| vehicle-rt-core, vehicle-connectivity-node, vehicle-hil-bench, vehicle-linux-node, vehicle-mcp | yellow (`needs-claude-review`) | `ext/deepseek-readme-audit` |

**Do not touch:** `vehicle-defs` (red outside `docs/`), `vehicle-safety-node` and `vehicle-io-node` (red),
`HondaCl250_Telemetry` (archived), every `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.claude/*`, `.github/*`,
`external/*`, `gen/*`, `DECISIONS.md`, `ARCHITECTURE.md`, `docs/archive/`, and any `local/` path. If a
red-zone file needs a fix, write it in the log under *For Claude*.

## Per repo, do these three checks on `README.md` only

1. **Paths.** Every file or directory the README names must exist (`ls`). Missing → find the real path
   with `git log --follow`/`grep`; fix the README. If it was removed on purpose, delete the sentence.
2. **Commands.** Every build/test/run command in the README: run the cheap ones (test, lint, `--help`)
   and confirm they work from a clean checkout. Fix the README when the command is wrong. Do not fix the
   code to match the README. Commands that need hardware, a server or a model: do not run, mark
   "not run" in the log.
3. **Stale terms.** `grep -n -i -E 'mailbox|H755|M4 |io-node|moto-|Cortex-M4 safety|ESP32 as sole'` on the
   README. Current facts (do not argue with them): safety path is the separate STM32G474 MCU
   `vehicle-safety-node` (D-118); rt-core is the STM32H743 (D-118); the mailbox is retired (D-118);
   `vehicle-io-node` is retired (D-072); repos are named `vehicle-*`. Fix only wording that is plainly
   wrong. Do not rewrite architecture text, do not add sections, do not change tone.

## Rules

- Smallest possible diff. No reformatting, no new sections, no new badges, no new dependencies.
- English only (D-125). No `/Users/...` paths, tokens or real ride data (public repos, D-033).
- Facts only from files you read in this checkout; if unsure, leave the line and list it in the log
  under *For Claude* with the file and line.
- Before every push: `python3 scripts/check_zones.py <repo> --base origin/main` (exit 2 = red path →
  revert it). Use the zone the script prints; add `needs-claude-review` to the PR body for yellow.
- PR body: what was wrong (old text → new text), how verified (command + result), what you skipped.

## Log

Create `external-ai/log/2026-11-29-deepseek-readme-audit.md` from `external-ai/log/TEMPLATE.md` first
(branch `ext/deepseek-readme-audit-log` in vehicle-workspace, `review: pending`), update and push it
after every repo. Finish with a one-line table: repo, PR URL, number of fixes, number of items left for
Claude.
