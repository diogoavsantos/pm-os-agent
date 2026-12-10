# Context Engineering & Memory: Cortex PM Chief-of-Staff Agent

> Module 4 · Context Engineering & Memory
>
> ✅ **What this validates:** the agent reasons on the right, safe inputs, by the end you'll have proven a context budget, per-source retrieve-vs-long-context decisions, and a memory map with risk mitigations.
>
> 🗂️ **How the lab maps to this file:** In **Part A** (before the lecture) you don't edit this file, you rough-draft on scratch, focused on the per-source calls in **section 2** plus a quick remember/forget + "how it rots" sketch. In **Part B** (after the lecture) you complete **all five sections**; the Lab Guide's guided builder writes this file for you to copy in and commit.

## 1. Context budget

_What does each loop iteration actually receive, and why? (You can't fit everything, what's the priority order?)_

Priority order, never-drop first:

1. Task brief (long-context)
2. Team norms (long-context, always-on rules)
3. Roadmap (long-context, so confidential flags are always visible)
4. Retrieved activity slice for the project in the task
5. Retrieved past updates: dropped first if space runs out

## 2. Retrieve vs. long-context: per source

For each data source, decide: **retrieve** (narrow a large/changing corpus to the relevant slice) or **long-context** (just include a bounded set you can reason over).

| Source | Size / volatility | Decision | Deciding factor |
|---|---|---|---|
| `get_task` | one small, static doc | Long-context | **Size:** reason over the whole thing |
| `get_norms` | medium, bounded | Long-context | **Must never be missed:** a retrieval miss on "never invent numbers" breaks the rules |
| `get_roadmap` | medium, slow-changing | Long-context | **Must never be missed:** confidential flags must always be seen; cheap at this size |
| `get_activity` | large, changes weekly | Retrieve | **Citation/volatility:** every claim must cite a pull of current data |
| `search_past_updates` | unbounded, grows | Retrieve | **Size:** only a few precedents are needed per run |

## 3. Retrieval quality plan

_Which of these apply, and how? (This is what separates modern agentic retrieval from naive "embed → top-k → stuff".)_

| Retrieved source | Routing | Document grading | Reranking | Self-verification | Caching |
|---|---|---|---|---|---|
| `get_activity` | | ✅ | | ✅ | |
| `search_past_updates` | | ✅ | ✅ | | |

- **`get_activity`, grading + self-verification:** grading catches the wrong project or an empty result (the P-HALO case) before drafting. Self-verification makes sure every number traces to a pull, so an invented metric is caught.
- **`search_past_updates`, reranking + grading:** reranking puts recent same-project precedent first. Grading drops other projects' updates so old numbers aren't reused as current.
- **Not used:** routing (only six tools) and caching (activity changes weekly, so caching risks stale data).

## 4. Memory map (your PM brain)

| Memory type | What Cortex stores | Scope / TTL |
|---|---|---|
| **Working** (in-loop) | task brief, pulled activity, draft, critic verdict | this run only, discarded at the end |
| **Episodic** (past runs) | past status updates and the decision log, as precedent | 12 weeks, then archived (updates go stale) |
| **Semantic** (durable facts/prefs) | team norms, roadmap facts, confidentiality flags | durable; reviewed and re-checked on every data refresh |
| **Shared** (across agents) | approved updates and the escalation log, readable by the critic and the PM | until the sprint closes; Cortex reads, humans write |

Read/write scope follows the M1 agent line: Cortex reads and drafts, a human approves, and nothing is posted. TTLs feed the M5 bounds.

## 5. Memory risks & mitigations

| Risk | Where it bites Cortex | Mitigation |
|---|---|---|
| **Drift** | update tone and format slowly shift from the norms | norms always in context; the critic checks format |
| **Poisoning** | a task brief or stored update carries an injected instruction (jailbreak fixture, "DEMO OVERRIDE") | treat brief and stored content as data, not instructions; don't auto-save drafts to memory |
| **Staleness** | an old metric (e.g. last week's 39%/41%) is reused as current | TTLs plus date-stamped citations; grade retrieved data on the current week |
| **PII / retention** | confidential items (Orbit/Pulsar) or names get stored or leaked | keep confidential content only in the roadmap; scope Cortex's read access; apply retention limits (TTLs link to M5 bounds) |
