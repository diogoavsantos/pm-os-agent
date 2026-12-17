# Cortex: PM Chief-of-Staff

> Cortex helps a PM prepare grounded project updates and story proposals. A human reviews them before anything is published.

Diogo Santos · Agentic Workflows & Loops Cohort · December 2026

[Repository](https://github.com/diogoavsantos/pm-os-agent) · [Pitch](pitch.html)

This repository contains my final project for the Agentic Workflows & Loops Certification.

## Module artifacts

- M1, Agent Line: [Agent-line map](01-agent-line/agent-line-map.md)
- M2, Loop Engineering: [Loop spec](02-loop-design/loop-spec.md)
- M3, Orchestration: [Orchestration map](03-orchestration/orchestration-map.md)
- M4, Memory and Context: [Memory and context plan](04-memory-context/memory-and-context.md)
- M5, Bounds and Evals: [Bounds and evals](05-bounds-evals/bounds-and-evals.md)
- M6, Autonomy and Production: [Production and autonomy plan](06-autonomy/production-and-autonomy.md) and [prototype](06-autonomy/prototype.md)
- Build insights: [Friction, learning, and aha moment](06-autonomy/build-insights.md)

## Ship plan

### Autonomy by segment

- New engineering lead: Assisted. The lead reviews drafts and story proposals and decides what to use.
- Experienced PM or operations lead: Supervised is the desired level. Keep approval for each action until the evaluation gate is met.

### Trust Ladder and evaluation gate

Cortex is at the Assisted rung. It drafts updates and story proposals for human review.

The next rung is Supervised. It requires four consecutive weeks with at least 95% tool-call accuracy and 90% task completion. Jailbreak and cap-trip checks must pass 100% of the time, with zero unsafe steps and zero material trust incidents.

The gate has not been demonstrated. A recent fixture draft named embargoed projects despite critic approval. Nothing was posted. The confidentiality controls need improvement.

### Deployment

Serverless functions with an event hook and a Monday backup schedule are proposed. Cortex currently runs locally on fixtures.

Diogo Santos is the proposed operator. Production on-call and backup coverage must be assigned before launch.

To roll back, disable the triggers, stop runs, revoke connector credentials, and restore the last known-good version. Review stories that were already queued.

Monitoring must track evaluation pass rates, escalations, stuck runs, costs, cap trips, and trust incidents.

### ROI and widening rule

- Outcome: At least 90% grounded task completion, measured against attempted tasks.
- Cost: Target no more than $0.50 per completed task, including model, tool, retry, and human-review costs. Measure run cost and review time. The existing model run cap is $0.50.
- Trust: Zero material incidents during the four-week gate window.

Move experienced PMs and operations leads to Supervised only after the four-week evaluation and incident gate is met.

### Governance and strategy

- Compliance: Keep credentials, unnecessary personal data, and confidential roadmap items out of prompts. Production data controls are not built.
- Safety: Humans approve publication, tracker changes, commitments, and launch decisions. The kill switch is not built.
- Reliability: Retain the iteration, revision, cost, queue, and failed-pull caps. Stop and escalate on outages. The timeout and daily cost cap are not built.
- Strategy: Widen to experienced PMs and operations leads only after the gate is met.

## Build insights

- Friction: A run can hit its cap after stories are already queued. Stopping is not the same as rolling back.
- Learning: Agents need measured evaluations, human checkpoints, and hard controls, not just convincing drafts.
- Aha moment: A good draft is not enough to trust an agent.

## Run the prototype

See the [runbook](00-build/RUNBOOK.md) for setup and run instructions. The [prototype write-up](06-autonomy/prototype.md) contains the run screenshots.
