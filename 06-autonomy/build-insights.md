# Build Insights: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 4, what you learned building it
>
> ✅ **What this validates:** you can reflect on what building it taught you, by the end you'll have proven the friction, the learning, and the aha that changes how you'd design your next agent.

## Friction

The hardest part was defining bounds that actually stop the agent. A run can hit its cap after stories are already queued, so stopping is not the same as rolling back.

## Learning

- Agents need measured evaluations, not just convincing drafts.
- Human checkpoints keep consequential decisions under human control.
- Hard controls are needed to stop unsafe actions.

## Aha moment

My aha was that a good draft is not enough to trust an agent. It also needs measured evaluations, human checkpoints, and controls that stop unsafe actions.

## What you'd do differently

I would build and test hard controls earlier, including audience-based access, a kill switch, and a way to handle queued work after a stop.
