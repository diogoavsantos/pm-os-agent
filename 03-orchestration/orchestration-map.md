# Orchestration Map: Cortex PM Chief-of-Staff Agent

> Module 3 · Orchestration & Subagents, ★ Deliverable 3
>
> ✅ **What this validates:** nothing advances unchecked, by the end you'll have proven a justified topology, a roster, and a validator with a defined fail action.
>
> Builds on your M2 Loop Spec. Only split one agent into a team when there's a real reason, coordination has a cost.

## 1. Why split? (or why not)

Split for one reason only: **independent validation.** Separation of concerns, parallelism and context-window pressure don't apply. It's a single task that can't be split (one draft, one output), and context size is not a constraint today.

The critic must be independent so it doesn't inherit the writer's blind spots. A writer checking its own draft tends to approve its own invented numbers or dates. In the M3 demo the separate critic caught exactly those.

Revisit the context-window answer if Cortex starts pulling many projects at once.

## 2. Topology

**Pattern:** single + one subagent (the critic)

```
[PM task] → [Cortex: pulls data, drafts update + stories]
          → [Critic]
              pass → [PM review checkpoint] → queued (never auto-sent)
              fail (wrong figure / date missing support) → back to Cortex, max 2 revisions → escalate to human
              fail (false date / false commitment) → human immediately
```

## 3. Roster

| Agent / subagent | Responsibility | Runs which Loop Spec |
|---|---|---|
| Cortex | pulls data, drafts the update, queues stories | M2 loop |
| Critic / Validator | checks the draft against checks a–d before it advances | validation loop |

## 4. Communication & hand-offs

- **Cortex → Critic:** the proposed draft plus the source data Cortex pulled, as plain text in the same process.
- **Critic → Cortex or the PM:** a pass/fail verdict with reasons, in the same program.
- No MCP or A2A is used. It's optional, and a plain in-process hand-off is enough here.

## 5. The validator

- **What the critic checks:**
  - (a) The draft names the correct project and real PR/issue IDs from the pulled data.
  - (b) Every figure, date and status colour traces to pulled data, with no invented numbers.
  - (c) It respects the team norms: no unconfirmed ship or GA date, no launch gate marked, no confidential item in a company-wide update.
  - (d) Nothing is posted or committed, and stories are only queued.
  - Excluded: the story cap, because `propose_stories` already enforces it in code, and tone, because it's subjective.
- **Fail action:** revise first, then escalate. A wrong figure goes back to Cortex to fix. An invented date is revised, and escalated to a human if it can't be fixed. A false date or commitment (such as a false "posted" claim) goes straight to a human.
- **Revision cap:** 2. After two failed revisions, Cortex escalates.
- **Pass action:** the draft advances to the PM review checkpoint and is never auto-sent.

## 6. State: shared vs isolated

Minimal sharing: the critic sees only the source data and the draft, so it can't inherit Cortex's blind spots.

| Item | Shared or isolated |
|---|---|
| Source data Cortex pulled | **Shared.** The critic needs it to verify claims. |
| The proposed draft | **Shared.** It's what the critic checks. |
| Cortex's reasoning and message history | **Isolated** from the critic. |
| The critic's reasoning | **Isolated** from Cortex. |
| The revision count | Kept by the loop in `agent.py`, not by either agent. |
| The critic's verdict and reasons | **Shared back** to Cortex, so it can fix a failure. |

## 7. Cost & latency budget

The critic adds **1 extra model call per draft** (about 1.4k tokens in and 0.4k out, a fraction of a cent). On a clean pass, that's the whole cost. **Worst case at the cap of 2:** 3 critic calls and 2 extra Cortex redrafts, then a human escalation. An `[escalate-now]` failure skips the revisions and costs 1 critic call. The added delay before the PM sees a draft is a few seconds per critic call (estimated, not timed), so under about a minute even in the worst case. The extra cost is worth it, because nothing reaches the PM unchecked. M5 will turn these numbers into hard bounds.
