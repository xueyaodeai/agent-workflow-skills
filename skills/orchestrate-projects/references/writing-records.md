# Writing Project Records

Read when creating, resuming, or updating a task plan or project roadmap.

## Single writer and live sources

- Keep one authoritative writer per shared record: task owners update their task plan; the coordinator updates the roadmap and links to task evidence rather than copying logs or attempts.
- Reconcile drift-prone facts from their owning systems (Git revision from the repo, test/CI verdicts from the runner, external status from the tracker) before resuming.
- Store records under `$(git rev-parse --git-common-dir)/agent/` by default; check the repo remote before using a shared tracker.

## States and transitions

Use explicit states: `not_started`, `in_progress`, `blocked`, `complete`, `deferred`, `cancelled`.

- Do not close unfinished work as `partial`; keep it active or move it to an explicit non-complete state.
- Record only transitions that change a decision, blocker, dependency, delivery identity, or resumable next step. Add timestamps for drift-prone facts.

## Readability and history isolation

- Open in the user's language with: outcome, current state and gap, next action or decision needed, and delivery boundary.
- When a decision changes, update the current plan directly and move superseded choices to `## History` with a link or date. Never rely on a top “latest overrides below” note while leaving stale steps executable.
- Keep planned checks separate from observed verification results.
