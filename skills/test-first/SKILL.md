---
name: test-first
description: "Write the failing test before the code. Use when adding behavior, fixing a bug, or changing logic that has (or should have) tests."
---

# Test first

A test written after the code tells you what the code does. A test written first tells you whether it does what was wanted.

## The loop
1. **Red.** Write one small test for the next piece of behavior. Run it and watch it fail, for the reason you expect. A test that passes immediately, or fails for another reason, proves nothing yet.
2. **Green.** Write the least code that makes it pass. Resist adding what the test doesn't ask for.
3. **Refactor.** With the tests passing, clean up names and duplication. Run the tests again.
Repeat with the next behavior.

## Good tests
- Test behavior through the public interface, not private details. The test should survive a rewrite of the inside.
- One reason to fail per test. Name it after the behavior: `rejects_expired_token`, not `test2`.
- Use real objects where practical. Mock only what is slow, external or non-deterministic, and never the thing under test.
- Cover the edges the code will really meet: empty, one, many, the boundary value, invalid input, the failure of a dependency.
- Deterministic: no real clock, network, or random values without a seed.

## Bugs
Reproduce the bug as a failing test first. The fix is done when that test passes and stays in the suite.

## When there are no tests
Follow the project: find how it tests and where. If it has none, say so and ask before introducing a framework; meanwhile verify by running the code and report exactly what was run.

## Don't
- Don't weaken or delete a test to make it pass. If a test is wrong, say why and fix the test deliberately.
- Don't claim tests pass without having run them in this session.
