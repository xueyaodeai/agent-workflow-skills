---
name: orchestrate-projects
description: Coordinate work that needs a durable task plan or multi-task roadmap across sessions, repositories, or execution units.
metadata:
  version: 2.0.1
---

# Orchestrate Projects

Keep multi-session or multi-task work resumable through one authoritative record, clear ownership, and evidence-backed completion.

## 1. Choose the smallest level

- **Level 0 — current task:** Work can finish and be verified here with no need for durable tracking. Skip project files and references unless Git delivery or independent review specifically requires one.
- **Level 1 — resumable task:** One outcome spans sessions or environments. Maintain a single task plan using [assets/task-plan.md](assets/task-plan.md).
- **Level 2 — multi-task project:** Dependencies or ownership span multiple tasks, repositories, or environments. Maintain a single roadmap using [assets/project-roadmap.md](assets/project-roadmap.md).

Load only the reference needed for the current step:

| Need | Reference |
| --- | --- |
| Create, resume, or update a durable plan/roadmap | [references/writing-records.md](references/writing-records.md) |
| Manage task-scoped Git delivery, worktree isolation, or PR/MR cleanup | [references/git-delivery.md](references/git-delivery.md) |
| Run a required independent read-only review | [references/independent-review.md](references/independent-review.md) |

## 2. Establish and advance the plan

For durable work, reconcile drift-prone facts against live repositories and systems before resuming. Use `plan-outcomes` when detailed requirement or acceptance design is needed, writing into the active record rather than creating a second file.

If existing in-repo primitives cannot cover a required architecture change or non-trivial mechanism, first search GitHub or other open-source hosts for actively maintained frameworks or libraries. Evaluate candidates before writing custom code.

Split parallel work units only for independently observable outcomes, hard dependencies, or distinct permissions/devices. Give each unit its exact scope, bounds, required evidence, and return target; isolate concurrent repo writers with separate branches and worktrees.

During long-running execution, outline the plan up front and surface key findings, blockers, or direction changes while the user can still weigh in; skip routine updates when nothing has changed while waiting.

## 3. Close with verified evidence

Verify the exact delivered revision and environment. Keep four evidence states distinct: `pass` (verified on current subject), `fail`, `missing` (unrun, stale, or mismatched revision/env), and `manual` (pending human judgment). Installation or deployment needs its own evidence.

- **Level 0:** Close when the requested result and verification finish.
- **Level 1 / Level 2:** Also reconcile the task plan or roadmap so current state, evidence links, and next action match reality. Optionally validate template-shaped records with `python3 skills/orchestrate-projects/scripts/validate_project_docs.py <file>`.

## 4. Storage

Keep local durable records out of Git under `$(git rev-parse --git-common-dir)/agent/` (or another authorized local path outside Git) unless the user explicitly asks to track them. Use the project's own tracker for authorized shared records.
