---
name: finish-a-branch
description: "Wrap up finished work on a branch: clean commits, a clear description, and the right way to land it. Use when implementation is complete and it is time to commit, push or open a pull request."
---

# Finish a branch

## 1. Check the work
- Run the tests and the build. Don't proceed on failures.
- Read the full diff. Remove debug output, commented-out code, stray files, and anything unrelated.
- Make sure nothing secret is included (keys, tokens, .env files, credentials).

## 2. Commit
- Follow the repository's conventions (look at recent history).
- One logical change per commit. The message says what changed and why, not how.
- Subject line short and imperative ("Add retry to upload"); details in the body when needed.

## 3. Bring it up to date
- Merge or rebase the base branch as the project prefers. Resolve conflicts by understanding both sides.
- Run the tests again after resolving.

## 4. Land it the way this project does
Follow what the project's memory or docs say: push directly, or open a pull request. If it isn't recorded, ask once and note the answer for next time.

For a pull request:
- Title: the change in a line.
- Description: what and why, how it was tested, anything the reviewer should look at, and what is deliberately left out. Link the task or issue.
- Keep it reviewable; split very large changes when possible.

## Never
- Force-push or rewrite shared history without being asked.
- Push with failing tests, or skip hooks to get past a check.
- Merge your own pull request unless that is the agreed practice.

## Report
The branch, the commits or the pull request link, what was verified, and anything left for the user.
