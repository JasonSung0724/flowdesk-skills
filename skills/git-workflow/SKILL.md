---
name: git-workflow
description: "Use Git cleanly in a team: branches, commits, syncing, resolving conflicts, undoing mistakes. Use when starting work, committing, rebasing or merging, or when the repository is in a confusing state."
---

# Git workflow

Follow the repository's own conventions first: read its contributing notes and recent history.

## Branches
- Short-lived branches off the up-to-date main branch, one piece of work each, named for it (`fix/login-redirect`).
- Integrate often. A branch that lives for weeks collects conflicts.
- Never commit straight to the main branch unless that is the team's practice.

## Commits
- One logical change per commit; the project builds and tests pass at each.
- Message: an imperative subject under about 70 characters ("Add retry to upload"), a blank line, then *why* when it isn't obvious. Use the project's format (such as Conventional Commits) if it has one.
- Review the diff before committing. Stage deliberately; never sweep in unrelated files, build output, or secrets.

## Staying in sync
- Fetch and bring in the main branch regularly, by rebase or merge as the project prefers.
- Rebase only your own unshared commits. Never rewrite history others have pulled.
- After resolving conflicts, run the tests.

## Conflicts
Understand both sides before choosing: what did each change intend? Often the answer is both, combined. Never resolve by blindly taking one side. If it is unclear, ask the author of the other change.

## Undoing
| Situation | Do |
|---|---|
| Wrong change, not committed | Restore the file |
| Wrong last commit, not pushed | Amend, or reset softly and recommit |
| Wrong commit, already pushed | Revert it with a new commit |
| Lost work after a reset or rebase | Find it in the reflog |
| Committed a secret | Rotate the secret first; then remove it from history |

## Safety
- No force-push to shared branches; where rewriting your own pushed branch is needed, use the form that refuses if someone else pushed.
- Don't skip hooks or checks to get a commit through.
- Look before destructive commands (hard reset, clean, branch delete): check what will be lost.
