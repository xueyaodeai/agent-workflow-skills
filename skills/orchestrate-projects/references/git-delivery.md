# Git Delivery

Read for multi-writer Git isolation, delivery scope boundaries, or post-merge cleanup. For ordinary single-branch commits and PR/MR follow-ups, follow active repo rules.

## Delivery scope

Match the user's request and repo policy:

- `uncommitted_change_set`: verified working-tree diff only.
- `task_commit`: separable task-scoped commit(s).
- `externally_managed`: another owner or CI commits/merges.

## Isolation and post-merge cleanup

- Inspect branch, `git status --short`, and diff before editing; discover the repo's default branch rather than assuming `main` or `master`.
- Before concurrent writers touch the same repo, give each writer a dedicated branch and separate `git worktree` (never check out the same branch in two worktrees).
- Stage only task-owned files/hunks; if edits overlap inseparably with unrelated dirty-worktree changes in one file, stop and ask.
- After a PR/MR merges, verify merge status on the remote, sync the local default branch if needed, and clean up temporary branches or worktrees only when safe and authorized.
