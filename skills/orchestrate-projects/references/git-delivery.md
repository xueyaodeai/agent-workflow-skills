# Git Delivery

Read for task-scoped Git delivery, worktree isolation, or post-merge cleanup. For ordinary Level 0 local edits, follow active repo rules.

## Delivery contract

Match the user's request and repo policy:

- `uncommitted_change_set`: verified working-tree diff only.
- `task_commit`: separable task-scoped commit(s).
- `externally_managed`: another owner or CI commits/merges.

Execute explicitly requested delivery packages (e.g., edit + verify + commit + push + open PR/MR) in one pass without repeated prompts. Once a thread has pushed a branch and linked an active PR/MR, follow-up fixes for that task reuse the same branch and push to update the PR/MR after verification unless the user asks to hold pushing or branch separately.

## Isolation and change ownership

- Inspect branch, `git status --short`, and diff before editing. Discover the repo's default branch rather than assuming `main` or `master`.
- Before concurrent writers touch the same repo, use a dedicated branch and separate `git worktree`. Never check out the same branch in two worktrees.
- Keep process plans and logs out of Git unless tracking was explicitly requested.
- Never stash, reset, discard, or absorb unrelated dirty-worktree changes. Stage only task-owned files/hunks (never `git add .` in a dirty tree); if edits overlap inseparably in one file, stop and ask.

## Commit and post-merge reconciliation

- Verify against the exact working tree being delivered, then inspect staged files and full diff once for stray edits, secrets, or unexpected generated files before committing.
- After a PR/MR merges, verify merge status on the remote, sync local default branch if needed, and clean up temporary branches/worktrees only when safe and authorized.
