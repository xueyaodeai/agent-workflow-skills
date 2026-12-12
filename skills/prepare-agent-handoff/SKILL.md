---
name: prepare-agent-handoff
description: Prepare a compact, self-contained execution handoff when another task, agent, environment, schedule, or evaluation lacks context to continue reliably.
metadata:
  version: 2.0.1
---

# Prepare an Agent Handoff

Package only the context the destination lacks. Cite accessible files, revisions, and trackers instead of copying chat history. If no execution boundary exists and the work is authorized here, do it directly instead of writing a handoff.

## 1. Pick the smallest format

When the destination already inherits sufficient context, send a 3-line task delta:

```text
Task: <bounded objective>
Return: <deliverable>
Bounds: <only consequential limits>
```

For a fresh context, include only fields the destination cannot recover from inherited context or accessible links:

```text
Why: <goal and basis>
Outcome: <observable result>
Approach: <chosen route and any key tradeoff; omit if obvious>
Resume from: <authoritative source, revision or recheck instruction, current state>
Remaining work: <work the destination owns>
Bounds: <consequential scope, authority, or data limits>
Done when: <acceptance scenarios, verification method, and delivery boundary>
```

For a recurring schedule, external prompt, or evaluation case, load only the matching section of [references/contract-templates.md](references/contract-templates.md) and append its fields.

## 2. Extract and check gaps

Read supplied material, repo files, and live state before asking the user to repeat anything. Keep unresolved consequential decisions explicit rather than deferring them silently to an implementation agent; if needed, scope a bounded clarification handoff first.

Never invent permissions, facts, business rules, credentials, dates, or acceptance thresholds.

## 3. Deliver

Default to returning the contract directly in chat. For authorized local persistence outside Git, write under `$(git rev-parse --git-common-dir)/agent/` (or another accessible path) and link existing evidence rather than duplicating it.

Before returning, confirm:

- Every referenced source is accessible to the destination, and drift-prone state carries a revision, timestamp, or recheck step.
- Authority is preserved or narrowed, never expanded, and completion is observable.
- No secrets, internal troubleshooting or deliberations meant only for the sender, stale details, or empty sections remain.

Lead with the contract in the destination's language. Do not execute the handed-off work unless separately authorized here.
