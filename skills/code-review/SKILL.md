---
name: code-review
description: "Review a diff, branch or pull request for correctness, risk and clarity, or prepare your own change for review. Use before merging, when asked to review, or after finishing a piece of work."
---

# Code review

Review the change that was made, against what it was supposed to do.

## First, understand
- What is this change for? Read the task, the description, the linked issue.
- Read the whole diff once before commenting. Then read the surrounding code that the diff relies on.

## What to look for, in this order
1. **Correctness.** Does it do what was asked? Wrong conditions, off-by-one, null and empty cases, error paths, concurrency, wrong units or time zones.
2. **Safety.** Input that reaches a query, a shell, a file path or HTML. Secrets in code or logs. Missing permission checks. Data loss on failure.
3. **Fit.** Does it follow the project's existing patterns and rules (its CLAUDE.md, conventions, architecture)? Is something reimplemented that already exists?
4. **Tests.** Is the new behavior tested? Would the tests fail if the code were wrong?
5. **Clarity.** Names, dead code, comments that explain why. Only where it would trip the next reader.
6. **Scope.** Changes unrelated to the task. Missing pieces (migrations, docs, translations).

## How to report
- Order by severity. For each finding: where (file and line), what is wrong, a concrete case where it fails, and the suggested change.
- Separate "must fix" from "consider". Don't pad the list with style nits the linter would catch.
- Say what you checked and found fine, briefly, and what you did not check.
- If nothing is wrong, say so plainly.

## Receiving a review
- Read every comment before changing anything. Ask about any you don't understand.
- Check each claim against the code before acting: reviewers can be wrong. Push back with evidence when they are.
- Fix one item at a time and re-run the tests. Reply with what changed, not with thanks.
