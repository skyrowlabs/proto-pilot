---
commit_range: v0.3.0..HEAD
generated: "2026-12-27T04:01:45Z"
previous_release: v0.3.0
release: unreleased
status: in-flight
---

# Repository Report

> **Window:** unreleased (since v0.3.0) — `v0.3.0..HEAD` (157 commits, at `061c624`)

**Nothing but this report has changed since the last edition (`4e7df2c`).** Its
own commit and merge (`061c624`, PR #64) are the only commits after `81ec705`.

Nothing in this window has been released. All of it is on `develop`, waiting for
the release after v0.3.0.

**Corrections to the last edition**
- It said the revise verbs had no live run. `docs/TODO/living-plans.md:148-160`
  records one, on 2026-11-11 (Risk 2).
- It said prompts alone enforce the step cap. On the `claude-code` backend the
  schema enforces it when a plan is first made (Risk 4).

## Metrics

Every figure in this table is from the collected data, taken at `81ec705`. The
Window line above is stamped later, so it also counts the two commits of PR #64.

| Figure | Value |
| ------ | ----- |
| Commits | 155 |
| By type | docs 47 · chore 29 · fix 22 · feat 13 · test 10 · build 3 · refactor 1 (the other 30 have no conventional type) |
| Findings (`finding_count`) | 0, collected before this edition filed #65 |
| Holding tank | 1 plan, `planned`; ready queue empty; nothing awaiting review |

Most-changed files, by commits touching them: `docs/todo_index.json` 27,
`docs/TODO/living-plans.md` 23, `.skeletor.json` 21, `docs/ARCHITECTURE.md` 21,
`docs/CLI.md` 20, `protopilot/plan/pipeline.py` 19,
`docs/assets/skeletor-version.svg` 16, `protopilot/cli.py` 14.

The data has no line counts, coverage or test results, so none are given.

## What changed

Since the last edition: nothing. Across the window, the changes a release would
carry are:

- **CLI:** the prototyping layer is removed (`bb5058b`), a breaking change. A
  brief can be stated with `--goal`, `--for`, `--horizon`, `--must` and `--not`
  (`dbfd81b`).
- **Revising a plan:** `proto answer`, `proto topic add`, `drop` and `rename`, and
  `proto research` (merged in `667b2fd`, PR #44).
- **Research:** a refused stream is kept and asked once more (`434c498`,
  `7175d96`). A finding can cite every page it draws on (`8c7e14b`). Transcripts
  no longer record the machine (`1263f73`).
- **Plan output:** first steps have word caps (`9ee1427`). A step on a topic with
  no backing is flagged and raises a question (`2c26471`).
- **Repository:** the tree was scrubbed and marked public (`45b57ec`, `589fc97`).
- **Tooling:** skeletor is at v0.104.0 (`21b52a2`). The two agent-lane drainers
  run weekly, on Wednesdays (`a1512b2`).

## Risks

None of these is new code risk since the last edition. Risk 3 is newly reported.

1. **The next release breaks v0.3.0 users of the app commands.** Fourteen
   commands are gone (`bb5058b`). The only notice in the CLI is `OLD_ROWS`
   (`protopilot/cli.py:40`), printed by `proto ls` alone (`:592`). **Not filed:**
   release notes belong to the release skill.
2. **The revise verbs have been used live once, before later fixes.** That use
   covered `answer`, `topic add` and `research`
   (`docs/TODO/living-plans.md:148-151`). The record shows no live `topic drop` or
   `topic rename`, and no live revise run since the refused-stream fixes
   (`434c498`, `7175d96`). **Not filed:** this needs live calls.
3. **Two documents every agent is sent to still describe a private repository.**
   The visibility check is ticked as `PUBLIC`
   (`docs/implementations/spec/scrub-for-public.md:153`).
   - `docs/NOTES.md:52` says "The repo is still private". **Filed as #65.**
   - `AGENTS.md:204-212` allows direct commits to `develop` and says the exemption
     expires the day the repo goes public. Direct commits have continued, most
     recently `a1512b2`. **Not filed:** keeping or ending the exemption is the
     maintainer's decision.
4. **`--not` is never checked, and the step cap is only partly enforced.**
   - `--not` reaches the model as prompt text (`protopilot/plan/passes/__init__.py:85-87`,
     `protopilot/plan/passes/scope.py:73`). No check in
     `protopilot/plan/verify.py` reads it.
   - The step cap is a schema pattern only while a plan has no steps
     (`protopilot/plan/passes/start.py:63-64`). Repair and promotion only ask for
     it. The API backend turns the pattern into a description
     (`protopilot/llm.py:99-121`), and `start.apply` does not check length
     (`protopilot/plan/passes/start.py:114-122`).
   - **Not filed:** `start.py:55-61` gives the reason for the looser cap, and
     whether to check `--not` is a design choice.
5. **Three known gaps in revising a plan have no task box.** Phase 2's boxes are
   all ticked (`docs/TODO/living-plans.md:229-240`), so work driven by the boxes
   would miss them:
   - Refreshing *Where to start* after `topic add` or `research` was decided on
     2026-11-25 and is not built (`:261-263`).
   - One answer closes two open questions with the same text (`:302-303`,
     `protopilot/cli.py:477`).
   - `TopicResearch.topic` is not validated as a slug (`:304-305`,
     `protopilot/plan/model.py:153`).
   - **Not filed:** the plan already records all three.
6. **Transcripts written before `1263f73` keep the machine's details.** The scrub
   runs only on new calls (`protopilot/llm.py:305`, called at `:479`). **Not
   filed:** rewriting evidence that is already hashed is a decision.
7. **This report merges with no person reading it** (`AUTO_PUSH`,
   `scripts/reporting/jobs.py:379`). The anchor check reads its frontmatter and
   Window line, not its claims (`scripts/docs/release_window.py:175-200`). Both
   corrections above were errors that reached `develop` this way. **Not filed:**
   auto-merge was switched on deliberately.

**Closed from the last edition:** whether the drainers are installed.
`./pp report cron --check` matches the live crontab. `./pp report watch` shows
both ran on 2026-12-16 and 2026-12-23 and found nothing workable. #65 is in the
`agent-task` lane, next due 2026-12-30 at 02:15.

## What is unfinished

The ready queue is empty. The holding tank has one plan:

1. [Living Plans](../../TODO/living-plans.md) is `planned`, not ready.
   - **Phase 1** has no box ticked (`docs/TODO/living-plans.md:87-102`). It waits
     on the operator: their five lines are open for both agent runs (`:128`, `:146`).
   - **Phase 2** is built, apart from the gaps in Risk 5.
   - **Phases 3–5** and the acceptance list have no box ticked (`:343-478`).

Outside the tank, #65 is the only open issue. Filed plans still carry two deferred
items: API-backend research (`docs/implementations/spec/plan-prototypes.md:144`,
`:217`), which Living Plans has since ruled out (`docs/TODO/living-plans.md:432-434`),
and the CI check after the removal
(`docs/implementations/spec/remove-prototyping.md:426`).
