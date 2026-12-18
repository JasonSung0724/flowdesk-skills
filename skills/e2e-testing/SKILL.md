---
name: e2e-testing
description: "Write and maintain reliable end-to-end tests that drive a real app through its UI. Use when adding browser or app tests for critical user journeys, or fixing flaky ones."
---

# End-to-end testing

End-to-end tests are slow and costly, so keep them few and make each one count: the journeys that must never break.

## What to cover
Sign in, the core job the product exists for, anything involving money, and the paths that broke before. Leave edge cases and logic to faster unit and integration tests.

## Writing reliable tests
- **Select like a user**: by role and visible name or label; add a dedicated test id where that isn't possible. Never by styling classes or deep structure.
- **Wait for conditions, never for time**: wait until the element is visible, the request finished, the text appeared. Fixed sleeps are the main cause of flaky tests.
- **Assert what the user would see**: the confirmation, the new row, the changed total. Not internal state.
- **Independent**: each test sets up its own data and can run alone, in any order, in parallel.
- **One journey per test**, named for it.

## Data and environment
- Create data through the API or fixtures, not through the UI of another test.
- Clean up, or use unique data per run.
- Run against an environment you control; stub third parties you can't.
- Sign in programmatically once and reuse the session where the framework allows.

## Structure
Keep selectors and steps for a page in one place (a page object or helper) so a UI change is one edit. Keep assertions in the tests.

## When a test fails
First ask whether the product is broken. Use the trace, screenshot or video. If it is flaky: find the race (usually a missing wait or shared data) and fix it. Don't add retries to hide it, and don't leave a failing test disabled without a note and an owner.

## In CI
Run on every change to the main branch at least. Keep artifacts from failures. Watch the total time; split or parallelize before it becomes something people skip.

## When a tool you need is missing
Driving the app needs a browser automation tool and the project's test runner. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Playwright; the runner is installed in the project), and what you did instead. A check that wasn't run is reported as not run.
