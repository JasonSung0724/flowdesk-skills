---
name: systematic-debugging
description: "Find the real cause of a bug, test failure or unexpected behavior before changing code. Use for any defect, flaky test, crash, performance regression or 'it worked yesterday'."
---

# Systematic debugging

Fix causes, not symptoms. No fix is proposed before the cause is understood.

## 1. Reproduce
- Get a reliable way to see the failure: exact steps, input, environment. Write it down.
- If it can't be reproduced, gather more evidence (logs, the failing run's output, versions) instead of guessing.
- Read the whole error message and stack trace. The answer is often in the part that was skimmed.

## 2. Narrow it down
- What changed? Check recent commits, dependency updates, configuration, data.
- Find a case that works and one that fails; list every difference between them.
- Halve the search space: bisect commits, comment out half, feed smaller input, add a log at the midpoint of the data's path.
- In a system of several parts, check at each boundary what goes in and what comes out, and find the first place it is wrong.

## 3. One hypothesis at a time
- State it: "X is wrong because Y, so I expect to see Z."
- Test it with the smallest possible change or observation. One variable at a time.
- If it's wrong, discard it and say so. Don't stack a second fix on a failed first.

## 4. Fix
- Write a test (or a script) that fails because of the bug.
- Make the smallest change that addresses the cause.
- Run the new test, then the surrounding tests.
- Look for the same mistake elsewhere in the codebase.

## When to stop and rethink
After three failed fixes, stop. The model of the problem is wrong: question the assumptions, re-read the code path from the start, or ask the user. Say plainly what was tried and what was learned.

## Report
What the cause was, how it was confirmed, what was changed, what was verified, and anything related that was noticed but not changed.
