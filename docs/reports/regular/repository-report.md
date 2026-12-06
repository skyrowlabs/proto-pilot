---
commit_range: v0.3.0..HEAD
generated: "2026-12-06T04:00:43Z"
previous_release: v0.3.0
release: unreleased
status: in-flight
---

# Repository Report

> **Window:** unreleased (since v0.3.0) — `v0.3.0..HEAD` (145 commits, at `d8facc1`)

Nothing in this window is in production. All of it is on `develop`, waiting for
the release after v0.3.0. That release removes fourteen commands (`bb5058b`),
adds the brief flags (`dbfd81b`) and adds five verbs that revise a finished plan
(merged in `667b2fd`, PR #44).

**Nothing meaningful changed since the last edition (`3e14f6b`).** The only
commits after it raise two floors in `scripts/requirements.txt` (`79deae6`,
`df607d8`). No file under `protopilot/` or `tests/` changed, so every location
cited below still holds at `d8facc1`.

## Metrics

The collected data was taken at `27ce785` and counts 139 commits; the window at
`d8facc1` has 145. The six it misses are the last edition's commit, the two
dependency bumps and their three merges. Every figure below is the collected
data's, at `27ce785`.

| Figure | Value |
| ------ | ----- |
| Commits | 139 |
| By type | docs 44 · chore 25 · fix 22 · feat 13 · test 10 · build 1 · refactor 1 (the other 23 have no conventional type; `git log --merges v0.3.0..HEAD` counts 27 merge commits) |
| Captures this job filed and still open (`finding_count`) | 0 |
| Holding tank | 1 plan, `planned`; ready queue empty; nothing awaiting review |

Most-changed files, by number of commits touching them:
`docs/todo_index.json` 27, `docs/TODO/living-plans.md` 23, `docs/ARCHITECTURE.md` 21,
`docs/CLI.md` 19, `protopilot/plan/pipeline.py` 19, `.skeletor.json` 18,
`protopilot/cli.py` 14, `docs/assets/skeletor-version.svg` 13, `README.md` 11,
`AGENTS.md` 10; then 9 each for `protopilot/plan/render.py` and
`tests/test_plan_revise.py`. The collected data has no line counts, coverage or
test results, so this report gives none.

## What changed

The edition before last covered everything up to `8b727f2`, listed by subsystem:
the brief, *Where to start*, the worked example, the removal of prototyping,
research, and plans in the registry. Nothing there has been reverted. This section
covers what came after it.

**Revising a finished plan (`protopilot/cli.py`, `protopilot/plan/pipeline.py`, `revising.py`)** — new since the edition before last
- Five new top-level verbs: `proto answer` (`4427995`, `protopilot/cli.py:450`),
  `proto topic rename` (`8f99736`, `:489`), `proto topic drop` and `add`
  (`0f61b2a`, `:505`, `:524`), and `proto research SLUG` (`7b4dbaa`, `:542`). Each
  one runs as its own job and lands through `_land`
  (`protopilot/plan/pipeline.py:732`). If that fails, the old tree is put back
  (`after_revise_failure`, `:1049`).
- A drop removes the topic's links, its step and any source no other topic cites.
  It sets aside a dream that extended the topic, and it remembers the topic in
  `dropped_topics` (`protopilot/plan/revising.py:46-85`). Adding a dropped title
  again prints why it was dropped (`:88-101`).
- After either verb, repair may move only what touches the changed topic
  (`unsettled`, `protopilot/plan/passes/repair.py:160`). `connect` and `consider`
  take `only=SLUG` on a re-research.
- `7b3722a` derives a third stamp, *partly researched*, from the ledger. Nothing is
  stored (`protopilot/plan/render.py:122-132`). `sources_fetched` now also refuses
  a plan stamped researched when none of its topics cites a page.
- Replay. `5f31965` and `5c5e9e0` replay only a try that is marked
  `<slug>.pending.json`, and only while the mark's transcript hash and prompt
  fingerprint still match (`protopilot/plan/ledger.py:191-249`).
- Tests: `tests/test_plan_revise.py`, `_edges.py`, `_mark.py`, `_bugs.py` and
  `_review.py`. `e82d220` fixes what review of #44 found.

**Research failures and evidence (`protopilot/llm.py`, `protopilot/plan/ledger.py`, `passes/research.py`)**
- `434c498` and `7175d96` keep a refused research stream as
  `<topic>.refused-<n>.jsonl` and retry once. The next number is one past the
  highest already on disk (`protopilot/plan/ledger.py:151-174`). Closes #56 and #48.
- `1263f73` cuts the init event down to its tools and MCP servers before a
  transcript is written (`protopilot/llm.py:302-330`). Closes #51.
- `8c7e14b` lets a finding cite up to three pages. An answer in the old one-URL
  shape is upgraded when it is read (`protopilot/plan/passes/research.py:119-130`).
  Closes #53.
- `2c26471` marks the step of a topic with no backing research and raises an
  open question for it. Both come from the ledger and are never stored
  (`protopilot/plan/render.py:108-114`, `:171`, `:191`). Closes #49.
- `6fe1aab` corrects `proto plan --help`: scope fills only a blank goal. Pinned by
  `tests/test_brief_help_matches_scope.py`. Closes #52.

**Going public (docs only)** — `5bea024` through `589fc97`
- The repo was made public after `45b57ec`. `931b6ed`, `7fed1c1` and `e0b38bc`
  remove personal attribution and hints of private projects. `f3c4b8f` trims
  `README.md` to the hero, getting started and one worked example.

**Skeletor (`.skeletor.json` v0.88.0 → v0.94.3)**
- `41409f5` (v0.88.0 → v0.93.1), `89e70d4`, `8295cca`, `6c5397d` and `a2103ac`,
  merged in `9911b6c`. They bring `tests/test_like_ci.py`,
  `tests/test_upgrade_is_finished.py`, `tests/test_template_divergence_allowlist.py`
  and `tests/test_release_freeze_allowlist.py`.

**Script dependencies (`scripts/requirements.txt`)** — new since the last edition
- Dependabot raises `click>=8.5.0` to `>=8.5.1` (`79deae6`, PR #58,
  `scripts/requirements.txt:11`) and `pyyaml>=6.0.3` to `>=6.0.4` (`df607d8`,
  PR #59, `:13`). Only the floors moved; `pyproject.toml` is unchanged.

**Release bookkeeping (`scripts/release_freeze_allowlist.yaml`)**
- `27ce785` holds v0.2.1 as a release without a frozen edition, as ruled on
  2026-11-28.

## Risks

1. **The next release breaks every v0.3.0 user of the app verbs.** This is
   unchanged since the last edition. Fourteen commands are removed outright
   (`bb5058b`). The only notice is `OLD_ROWS` (`protopilot/cli.py:40`), and only
   `proto ls` prints it (`:592`). The spec's CI-at-merge-SHA box is still
   unticked (`docs/implementations/spec/remove-prototyping.md:426`). **Not filed:**
   release notes belong to the release skill.
2. **The release now also ships five verbs that rewrite a plan in place, and no
   live run has exercised them.** All the evidence is scripted backends in
   `tests/test_plan_revise*.py`. The dogfood record has no revise run
   (`docs/TODO/living-plans.md:114-148`). The replay rules are the most delicate
   part (`protopilot/plan/ledger.py:191-249`). Two of them were corrected after
   merge review (`5f31965`, `5c5e9e0`).
3. **`topic add` and `research` leave *Where to start* as it was**, so a plan whose
   purpose moved keeps steps for the old one. The fix was decided on 2026-11-25
   and is not built (`docs/TODO/living-plans.md:261-263`). **Not filed:** it is
   already work in the holding-tank plan.
4. **Two edges were seen and left open in the plan:** one answer closes two open
   questions that have the same text, because answers are keyed by text
   (`protopilot/cli.py:474-477`); and `TopicResearch.topic` is not checked as a
   slug (`protopilot/plan/model.py:153`), although the ledger builds file names
   from topic slugs. Both are recorded at `docs/TODO/living-plans.md:302-305`.
   **Not filed:** they already live in the plan.
5. **Transcripts written before `1263f73` still carry the machine fingerprint.**
   The scrub runs only on new calls (`protopilot/llm.py:305`). No such transcript is
   tracked here: the only tracked stream is `tests/fixtures/research_phase1.jsonl`,
   and the example tree's `.protopilot/` is empty. A plan tree made earlier and
   shared later does leak it. **Not filed:** whether to rewrite evidence that is
   already hashed is a decision.
6. **#54 is open.** A page fetched under a redirecting URL becomes two sources.
   `5c9e8e6` documents that a fetch record does not include a followed redirect.
7. **`--not` and the step cap are still enforced by prompts alone**
   (`protopilot/plan/passes/scope.py:96`, `protopilot/plan/passes/start.py:55-64`,
   `protopilot/plan/passes/repair.py:45-46`). Live coverage is still the same
   three runs, all on `claude-code`, and `deep` has never run live. The ledger
   still judges a fetch from CLI fields nobody documents
   (`protopilot/plan/ledger.py:70`). On the API backend, research is refused
   (`protopilot/llm.py:124-129`). **Not filed:** these need live calls or a
   person's reading.
8. **This report lands on `develop` with no person reading it**, and the anchor
   check only confirms that the frontmatter fields exist. It never compares them
   to `git` (`scripts/docs/release_window.py:177-199`). **Not filed:** the check is
   template-owned, so the fix belongs in skeletor.

The last edition's risk about re-rendering the committed example tree is still
true (`docs/examples/squirrel-survival.md:154-158`). #51, the reason that tree
left its transcripts out, is now fixed. No transcripts have been added back.

## What is unfinished

1. [Living Plans](../../TODO/living-plans.md) is `planned`, not ready, with 27
   unchecked boxes. Phase 2 (revise a plan) has all eight boxes ticked
   (`docs/TODO/living-plans.md:229-240`). Phase 1 has none ticked
   (`:87-102`): both agent runs still have the operator's five lines open
   (`:128`, `:146`), and neither counts toward the three operator runs. Phases
   3–5 and the acceptance list have not started (`:343-477`).

Open outside the tank: GitHub issue #54. The two deferred items from filed plans
are still open: API research
(`docs/implementations/spec/plan-prototypes.md:144`, `:217`) and the CI check
after the removal (`docs/implementations/spec/remove-prototyping.md:426`).
