---
commit_range: v0.3.0..HEAD
generated: "2026-12-20T04:01:13Z"
previous_release: v0.3.0
release: unreleased
status: in-flight
---

# Repository Report

> **Window:** unreleased (since v0.3.0) — `v0.3.0..HEAD` (155 commits, at `81ec705`)

Nothing in this window is in production. All of it is on `develop`, waiting for
the release after v0.3.0. That release removes fourteen commands (`bb5058b`),
adds the brief flags (`dbfd81b`) and adds five verbs that revise a finished plan
(merged in `667b2fd`, PR #44).

**The product did not change since the last edition (`f2d3626`).**
`git diff --stat 0a69afe..HEAD -- protopilot pyproject.toml` is empty. The eight
commits after it are three skeletor upgrades, the drainer schedule and the
merges, so every `protopilot/` location cited below still holds at `81ec705`.

## Metrics

The collected data was taken at `81ec705`, which is HEAD. Every figure below is
the collected data's.

| Figure | Value |
| ------ | ----- |
| Commits | 155 |
| By type | docs 47 · chore 29 · fix 22 · feat 13 · test 10 · build 3 · refactor 1 (the other 30 have no conventional type) |
| Captures this job filed and still open (`finding_count`) | 0 |
| Holding tank | 1 plan, `planned`; ready queue empty; nothing awaiting review |

Most-changed files, by number of commits touching them:
`docs/todo_index.json` 27, `docs/TODO/living-plans.md` 23, `.skeletor.json` 21,
`docs/ARCHITECTURE.md` 21, `docs/CLI.md` 20, `protopilot/plan/pipeline.py` 19,
`docs/assets/skeletor-version.svg` 16, `protopilot/cli.py` 14, `README.md` 11;
then 10 each for this report and `AGENTS.md`. The collected data has no line
counts, coverage or test results, so this report gives none.

## What changed

The last edition covered everything up to `0a69afe`. This section covers what
came after it.

**Skeletor (`.skeletor.json` v0.94.3 → v0.104.0)** — `ee10774`, `a2ec3ff`, `21b52a2`; merged in `b11423f` (PR #62) and `81ec705` (PR #63)
- A comment-budget gate: `scripts/check_comment_budget.py`, with caps in
  `scripts/comment_budget.json:3-8` (module 31, def 6, test 62, block 49). The
  caps only go down. Rules are in `docs/rules/comments.md`.
- Holds that say when they lift: `scripts/holds.py`, `scripts/holds_allowlist.yaml`,
  `scripts/exemption_holds.py`. `pp doctor` asks the `releases_when` condition
  (`cli/doctor.py`, documented at `scripts/template_divergence_allowlist.yaml:9-11`).
- An identity guard, `scripts/identity.py`. `cli/__init__.py` conflicted on this
  tree's group docstring, and the guard was ported by hand (`ee10774`).
- `scripts/requirements.txt:19` adds `time-machine>=2.14` for `test clock-ahead`,
  and `:22` moves `black` from 26.10.1 to 26.12.0.
- Tests: `test_comment_budget.py`, `test_holds.py`, `test_identity.py` and
  `test_exemption_holds.py`, plus additions to seven existing test files.

**Reporting schedule (`scripts/reporting/jobs.py`, `scripts/reporting_schedule_allowlist.yaml`)** — `a1512b2`
- The `agent-task` and `agent-fix` drainers come off the schedule allowlist, so
  `pp report cron --install` now schedules them. `jobs.py:385-389` moves them
  from nightly to Wednesdays at 02:15 and 03:15.

**Issues**
- #54 (a redirecting URL becomes two sources) was closed as not planned on
  2026-12-15. The limit stays documented beside `ledger.normal` (`5c9e8e6`).

## Risks

1. **Unattended draft PRs now come from this tree every week.** This is new this
   window. The two lane drainers open a draft PR from the `agent-task` and
   `agent-bug` lanes, with no person present (`scripts/reporting/jobs.py:302`,
   `:312`, `:385`). The holding tank's ready queue is empty, so the first runs
   only have filed captures to draw from. This report did not check whether the
   crontab was reinstalled after `a1512b2`. **Not filed:** switching them on was
   a decision, and it has been made.
2. **The next release breaks every v0.3.0 user of the app verbs.** This is
   unchanged. Fourteen commands are removed outright (`bb5058b`). The only notice
   is `OLD_ROWS` (`protopilot/cli.py:40`), and only `proto ls` prints it (`:592`).
   The spec's CI-at-merge-SHA box is still unticked
   (`docs/implementations/spec/remove-prototyping.md:426`). **Not filed:** release
   notes belong to the release skill.
3. **Five verbs that rewrite a plan in place ship with no live run behind them.**
   All the evidence comes from scripted backends in `tests/test_plan_revise*.py`.
   The dogfood record has no revise run (`docs/TODO/living-plans.md:114-148`). The
   replay rules (`protopilot/plan/ledger.py:191-249`) had two corrections after
   merge review (`5f31965`, `5c5e9e0`).
4. **`topic add` and `research` leave *Where to start* as it was**
   (`docs/TODO/living-plans.md:261-263`). One answer closes two open questions
   that have the same text (`protopilot/cli.py:474-477`). `TopicResearch.topic`
   is not checked as a slug (`protopilot/plan/model.py:153`). **Not filed:** all
   three are already work in the holding-tank plan (`living-plans.md:302-305`).
5. **Transcripts written before `1263f73` still carry the machine fingerprint**,
   because the scrub runs only on new calls (`protopilot/llm.py:305`). None is
   tracked here. **Not filed:** whether to rewrite evidence that is already hashed
   is a decision.
6. **`--not` and the step cap are still enforced by prompts alone**
   (`protopilot/plan/passes/scope.py:96`, `protopilot/plan/passes/start.py:55-64`,
   `protopilot/plan/passes/repair.py:45-46`). `deep` has never run live, and on
   the API backend research is refused (`protopilot/llm.py:124-129`). **Not
   filed:** these need live calls.
7. **This report lands on `develop` with no person reading it.** The anchor check
   only confirms that the frontmatter fields exist
   (`scripts/docs/release_window.py:177-199`). **Not filed:** that check is
   template-owned.

## What is unfinished

1. [Living Plans](../../TODO/living-plans.md) is `planned`, not ready, and is
   unchanged since the last edition. Phase 2 has all of its boxes ticked
   (`docs/TODO/living-plans.md:229-240`). Phase 1 has none ticked (`:87-102`), and
   the operator still has five lines open on both agent runs (`:128`, `:146`).
   Phases 3–5 and the acceptance list have not started (`:343-477`).

No GitHub issues are open. Two deferred items from filed plans are still open:
API research (`docs/implementations/spec/plan-prototypes.md:144`, `:217`) and the
CI check after the removal (`docs/implementations/spec/remove-prototyping.md:426`).
