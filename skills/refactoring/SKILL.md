---
name: refactoring
description: "Improve the structure of working code without changing what it does. Use when code is hard to change or understand, before adding a feature to tangled code, or when asked to clean up."
---

# Refactoring

Refactoring changes structure, never behaviour. If behaviour changes, it is a different task: do them separately.

## Before
- Have a reason: a change that is hard to make, a bug that keeps recurring, code nobody can follow. "It could be nicer" isn't one.
- Make sure tests cover the behaviour. If they don't, write tests that pin down what the code does now, oddities included.
- Agree the scope. Refactor what the task touches, not the neighbourhood.

## How
- One small step at a time: rename, extract, inline, move. Run the tests after each. Commit when green.
- Never refactor and change behaviour in the same commit.
- If a step breaks the tests, undo it rather than debugging forward.
- For a large change, build the new path next to the old, move callers over gradually, then remove the old.

## What to look for
- Names that mislead or say nothing.
- Functions doing several things; long parameter lists; deep nesting (return early instead).
- Duplication of *knowledge* (the same rule in two places), not merely similar-looking lines.
- Code that reaches through several objects to get its data.
- Conditionals repeated on the same type or flag.
- Dead code, unused parameters, comments that restate the code.

## Restraint
- Three similar lines are better than a premature abstraction. Wait for the third real use.
- Don't add layers, options or patterns for futures that haven't arrived.
- Simpler is the goal: fewer concepts, less indirection. If the result is longer and cleverer, reconsider.

## Report
What was restructured and why, that behaviour is unchanged and how that was verified, and what was noticed but left alone.
