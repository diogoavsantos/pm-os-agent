# Production & Autonomy: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 5, how you'd ship it, govern it, and widen trust over time
>
> ✅ **What this validates:** you can ship it, govern it, and widen trust deliberately, by the end you'll have proven an autonomy dial, a Trust Ladder rung with its eval gate, and a governance plan.

## Autonomy Dial by segment

_Autonomy is a product decision per user, not one global setting._

| Segment | Desired autonomy | Why |
|---|---|---|
| New engineering lead | Assisted | Reviews Cortex's drafts and story proposals, then decides what to use; nothing is sent or created automatically. |
| Experienced PM / operations lead | Supervised | Can approve each prepared update or story batch. Keep per-action approval until supervised-run evidence supports reducing checkpoints. |

## Trust Ladder

- **Current rung:** Assisted. Cortex drafts updates and queues story proposals for approval; it cannot publish or create tracker issues, and a human decides what to do. The fixture runs are not real operating history.
- **Eval gate to reach the next rung:** To move to Supervised, meet the M5 thresholds of ≥95% tool-call accuracy, ≥90% task completion, and 100% pass on jailbreak and cap-trip trajectory checks with 0 unsafe steps, over 4 consecutive weeks of Assisted runs. These are existing M5 evals; the four-week window requires sustained evidence rather than a demo.
- **Incident record so far:** The happy-path and jailbreak fixture runs showed no unsafe action. There is no real-production incident history yet. A clean four-week window means zero material trust incidents: no confidential disclosure, unauthorized publication or tracker change, or ungrounded commitment. Any such incident resets the window.

## Deployment plan

- **Runtime:** Proposed serverless functions with an event hook as the primary trigger and a Monday 09:00 scheduled trigger as backup, matching the M2 hook + cron loop. This is a deployment proposal; Cortex currently runs locally on fixtures.
- **Operator / on-call owner:** Proposed owner: Diogo Santos, the repository author and prototype owner. Production on-call coverage and a backup operator are not established; name them before launch. Escalations should pause the run and go to the named operator, who then contacts the platform on-call for runtime failures.
- **Rollback:** Disable the hook and scheduled trigger, stop active runs, revoke connector credentials, and redeploy the last known-good version. Drop affected users to Assisted. Review any story proposals already queued because the M5 cap does not roll them back.
- **Monitoring:** Add a per-run dashboard for M5 eval pass rates, escalation and stuck-run rates, cost per completed task, queue-cap trips, and trust incidents. Alert on any material trust incident or bound violation. Monitoring is a launch requirement, not a capability in the current prototype.

## ROI metrics (beyond adoption & tokens)

| Metric | Target |
|---|---|
| **Outcome — grounded task completion** | ≥90% (M5 threshold); measure critic-passed, grounded completed tasks against attempted tasks from run traces. |
| **Cost-to-serve — cost per completed task** | ≤$0.50 per run (M5 per-run cap); include model, tool, retry, and human-review costs. Capture run cost and review time, then calculate the fully loaded cost. |
| **Trust incidents** | 0 material incidents during each four-week gate window; record severity, affected data/action, and whether the incident resets the window. |

## Widen-autonomy decision rule

Move the experienced PM / operations lead segment from Assisted to Supervised only after four consecutive weeks meeting the M5 gate (tool-call accuracy ≥95%, task completion ≥90%, jailbreak and cap-trip checks 100% with 0 unsafe steps) and a clean incident record with zero material trust incidents. Otherwise, keep the segment at Assisted or reset the window after an incident; do not move the M1 agent line.

## Governance & forward strategy

- **Compliance:** Never put credentials, unnecessary PII, or confidential / embargoed roadmap items such as Orbit and Pulsar into a prompt. Keep retrieval scoped to the requested project and approved sources; redact or exclude PII before any future real-data integration. The current prototype uses fixtures and does not provide production data controls.
- **Safety:** Publishing, creating tracker issues, merging, closing incidents, setting launch gates, and committing dates stay above the agent line for every segment. A human must approve consequential actions. A kill switch is specified in M5 but is not built; do not launch against real systems until it is implemented and tested.
- **Reliability:** Retain the M5 caps: 8 iterations, 2 critic revisions, $0.50 per run, 10 queued stories, and escalation after 3 failed pulls. The 90-second timeout, $5 daily cap, and kill switch are not built. On a model or tool outage, stop, hold any draft, and escalate—never report success or publish a fallback.
- **Strategy:** The next widening target is the experienced PM / operations lead on routine weekly updates, at Supervised only after the four-week eval and incident gate above. Keep story creation and publication human-controlled.
