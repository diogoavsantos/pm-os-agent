# Agent Line Map: Cortex PM Chief-of-Staff Agent

> Module 1 · The Agent Line
>
> ✅ **What this validates:** every risky action has a clear owner, by the end you'll have proven an above/below-the-line map with HITL checkpoints, scored on reversibility, blast radius, and measurability.

## The workflow, decision by decision

List every discrete decision or action in your agent's workflow, then score each one and place it **above** the line (a human owns it) or **below** (the agent owns it). Borderline calls get an HITL checkpoint.

| Decision / action | Reversibility (H/M/L) | Blast radius (H/M/L) | Measurability (H/M/L) | Above / Below | HITL? |
|---|---|---|---|---|---|
| Pull project state + recent GitHub/Jira activity (read-only) | H | L | H | Below | not required |
| Decide which context is relevant to the task | L | H | M | Above | required |
| Draft the weekly leadership status update (private, not sent) | H | L | M | Above (Cortex drafts; human approves) | required before accepting the update |
| Decide tone and commitment level | L | H | M | Above | required |
| Flag potential project risks in the private draft (no official status change or notification) | H | L | H | Below | not required for the private flag |
| Choose which risks to escalate | L | H | H | Above | required |
| Propose a capped story batch for review (no tickets, assignments, or sprint commitments) | H | L | H | Below | not required to propose; required before creating or committing work |
| Authorize release of a leadership update, including company-wide publication | L | H | L | Above | required |

The Step 2 scores use the learner's answers, with missing values inferred by the assistant
at the learner's request. Medium measurability for drafting and tone/commitments
is inferred because checking facts does not fully establish completeness or appropriate wording.
The learner revised publication measurability to Low.
The learner's "low-medium" reversibility for tone/commitments is conservatively recorded as Low.
High measurability for private risk flags, escalation choices, and story proposals preserves the
learner's assessment; a human reviewer alone does not establish that correctness is measurable.

Step 3 applies the golden rule: only H/L/H actions sit Below without a checkpoint for that action.
Actions with Low reversibility or High blast radius remain Above with required human approval.
Drafting is borderline because measurability is Medium: Cortex can prepare the private draft
independently, but a human owns approval of the result. The learner approved this checkpoint
instead of making drafting entirely human-owned.
Permission to flag risks privately or propose stories does not authorize escalation, ticket
creation, sprint commitments, or publication.

## Decision justifications (based on the learner's reasoning)

1. Read-only retrieval stays below: mistakes are reversible, impact is limited, and source records allow verification (deciding factor: blast radius).
2. Context selection stays above because unsuitable information or missing context can distort roadmap decisions, even before anything is published (deciding factor: blast radius).
3. Draft approval stays above: drafts are reversible and private, but judging completeness and wording requires interpretation (deciding factor: measurability).
4. Commitment decisions stay above: promises can be difficult to reverse, affect many people, and require judgment to assess (deciding factor: blast radius).
5. Private risk flags stay below: they are reversible, affect no official status, and can be compared with evidence (deciding factor: blast radius).
6. Escalation choices stay above because inappropriate escalation can misdirect attention and have consequences that are difficult to undo (deciding factor: blast radius).
7. Story proposals stay below: they are editable suggestions, create no tracker records, and can be checked against requirements (deciding factor: blast radius).
8. Publication stays above: readers can act before corrections arrive, consequences spread widely, and communication quality is difficult to measure (deciding factor: blast radius).

## Agent anatomy (sketch)

- **Model:** Claude Haiku (`claude-haiku-5-5`) handles routine drafting and independent review. Uncertain cases go to a human. A stronger model does not resolve unclear permissions or replace human judgment. Consider model escalation only when evaluations of past decisions demonstrate a specific need.
- **Tools:** Read approved project state, activity, past updates, roadmap, and team norms. Propose a capped batch of stories for human review. Keep any write-like operation limited to the agreed Below-the-line scope. Provide no tools for publishing, creating or merging tickets, committing dates, or approving launch gates. Read access still requires authorization, especially for confidential information.
- **Memory:** Keep approved source documents and private drafts between runs. Discard working context when each run ends. Only human-approved review lessons can become persistent input to future runs, so future context uses reviewed information. The current build rereads fixtures and saves drafts locally. Persistent lesson storage and an approval process for it are design intentions, not implemented features.
- **Loop:** _placeholder, defined in M2 loop-spec.md_
- **Bounds:** _placeholder, defined in M5 bounds-and-evals.md_
- **Evals:** _placeholder, defined in M5 bounds-and-evals.md_

## The golden rule, applied

The decision justifications above name the deciding factor for each placement, including the
human approval checkpoint for drafting.

## Hardest call

Selecting relevant context was my hardest call because unfinished features can be included in a
roadmap update and influence decisions. Blast radius settled it, so a human must approve the
selected context.
