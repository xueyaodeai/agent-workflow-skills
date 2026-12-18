---
name: orchestrate-projects
description: Coordinate work that needs a durable task plan or multi-task roadmap across sessions, repositories, or execution units.
metadata:
  version: 2.1.0
---

# Orchestrate Projects

Keep multi-session or multi-task work resumable through one authoritative record, clear ownership, and evidence-backed completion.

## 1. Choose the smallest tracking shape

- **Single-turn local work:** Skip durable project files and references unless Git delivery isolation or independent review specifically requires one.
- **Resumable task:** Maintain a single concise task plan (objective, current state/gap, next action, acceptance checks, observed evidence).
- **Multi-task or multi-repo project:** Maintain a single roadmap tracking workstreams, dependencies, owners, decisions, and completion evidence.

Load only the reference needed for the current step:

| Need | Reference |
| --- | --- |
| Create, resume, or update a durable plan/roadmap | [references/writing-records.md](references/writing-records.md) |
| Isolate concurrent repo writers or reconcile post-merge branches/worktrees | [references/git-delivery.md](references/git-delivery.md) |
| Run a required independent read-only review | [references/independent-review.md](references/independent-review.md) |

## 2. Establish, delegate, and advance

Reconcile drift-prone facts against live repositories and systems before resuming. Use `plan-outcomes` when detailed requirement or acceptance design is needed, writing into the active record rather than creating a second file.

Split parallel or delegated work units only for independently observable outcomes, hard dependencies, or distinct permissions/devices. Package only the context the destination lacks (goal, scope, bounds, accessible files/revisions, required evidence, return target)—cite accessible sources instead of copying chat history, omit sender-only deliberations, and never expand authority. Isolate concurrent repo writers with separate branches and worktrees.

During long-running execution, outline the plan up front and surface key findings, blockers, or direction changes while the user can still weigh in; skip routine updates when nothing has changed while waiting.

## 3. Close with verified evidence

Verify the exact delivered revision and environment. Keep four evidence states distinct: `pass` (verified on current subject), `fail`, `missing` (unrun, stale, or mismatched revision/env), and `manual` (pending human judgment). Installation or deployment needs its own evidence.

Reconcile the active task plan or roadmap so current state, evidence links, and next action match reality before closing.

## 4. Storage

Keep local durable records out of Git under `$(git rev-parse --git-common-dir)/agent/` (or another authorized local path outside Git) unless the user explicitly asks to track them. Use the project's own tracker for authorized shared records.
