# Loop Spec: Cortex PM Chief-of-Staff Agent

> Module 2 · Loop Engineering, ★ Deliverable 2
>
> ✅ **What this validates:** the agent knows when to run and when to stop, by the end you'll have proven a one-page Loop Spec with a trigger, a definition of "done," and explicit stop conditions.
>
> Your one-page blueprint for how the work you handed to the agent (M1) actually *runs*.
> An agent is just a prompt that fires itself, this spec says when it fires, what "done" means, and what it needs to do the job. Living document; refine as the course progresses.

## 1. Trigger & loop type

**Chosen type:** hook (primary) + cron (backup)

**Hook:** fires when a user gives Cortex a direction or task, at any time.

**Cron:** fires every Monday at 9:00am. It runs the weekly update regardless of whether a human asked.

**Ruled out:**
- Heartbeat: nothing needs constant polling, and it would waste runs.
- Goal: one pass ends at a human checkpoint, so no iterate-until-validated loop is needed yet.

**Dedupe:** by task/message ID, so the same task never gets two drafts. The weekly cron skips any week that already has a draft.

## 2. Goal / definition of done

A status update draft is written from real pulled data, and any proposed stories are queued for approval. The critic has passed it. Cortex never publishes or sends.

## 3. Stop conditions

| Condition | What it looks like | What happens |
|---|---|---|
| **Success** | The critic returns `pass`. | Cortex saves the draft, queues the stories, and stops at the human checkpoint. |
| **Stuck / give up** | A data pull fails 3 times, the critic rejects 2 times in a row, 8 iterations pass without a pass, or the cost reaches $0.50. | Stop the run and log the reason. |
| **Escalate to human** | An item is confidential or embargoed, the task needs a public ship or GA date commitment, or a story batch is over the cap of 10. | Cortex stops and asks a human (HITL checkpoint from the agent line map). |

## 4. State

Within a run: message history, source log, revision count and running cost. Across runs: only the IDs of tasks already processed (for dedupe) and approved past updates. Scope is per project, with no cross-project confidential leakage. Working context is discarded after each run.

## 5. The five things a loop can lean on

| Component | For Cortex |
|---|---|
| **Work tree** (isolated workspace per run, a git worktree) | Not needed yet, because Cortex only reads and drafts and never edits shared files. Runs are not parallel. |
| **Skills** (reusable capabilities) | Not needed yet, because one drafting prompt covers the task. Revisit if the update format needs to be reused across projects. |
| **Plugins / connectors** (tools & access, optional if you don't have one yet) | Plan: swap the fixtures for Jira (project, activity, stories) and Drive or Gmail later. Today the read tools use dummy files in `fixtures/`, and `propose_stories` only queues for approval. |
| **Subagents** (independent check when the loop can't grade itself) | The critic already acts as an independent check. Full design is a placeholder → M3 `orchestration-map.md`. |
| **State tracking** | See §4. |

> Context plan (M4) and the hand-off to bounds & evals (M5) come in later modules, you'll add them to their own deliverables then, not here.

## Link to live loop

`00-build/agent.py` is the live loop. Its exits match §3:
- Success: critic `pass` stops at the human checkpoint.
- Stuck: `MAX_FAILED_PULLS` (3), `MAX_REVISIONS` (2 rejections), `MAX_ITERATIONS` (8), `COST_CAP_USD` ($0.50). Each stop prints its reason and appends a line to `run-output/stop-log.txt`.
- Escalate: an `ESCALATE:` output prints an escalation banner and is saved as a held draft.

Dedupe by task ID (§1) and the Monday 9:00am cron are design only. They are not built yet.

Run it from `00-build/`:
- `python agent.py` for the happy path
- `python agent.py missing-data` for the escalate path
