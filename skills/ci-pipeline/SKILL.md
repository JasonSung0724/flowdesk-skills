---
name: ci-pipeline
description: "Set up or improve continuous integration and delivery: what runs on each change, in what order, and how to keep it fast and trustworthy. Use when adding or fixing CI, or when builds are slow or flaky."
---

# CI pipeline

CI exists so that the main branch always works. A pipeline that is slow or flaky gets ignored, which is worse than none.

## What runs on every change
In order, cheapest first, failing fast:
1. Install dependencies from the lockfile (cached).
2. Format and lint.
3. Type check and build.
4. Unit tests.
5. Integration tests.
6. Security checks: dependency audit, secret scanning.
7. End-to-end tests for the critical journeys.
Run independent stages in parallel.

## Principles
- **Same commands locally and in CI.** One script per step that anyone can run.
- **Reproducible.** Pinned tool and dependency versions; no reliance on what happens to be on the runner.
- **Fast.** Aim for feedback in minutes. Cache dependencies and build output, split tests, skip what the change can't affect.
- **Trustworthy.** A red build means a real problem. Fix or quarantine flaky tests immediately, with an owner; never get used to re-running.
- **Required.** Merging needs green checks and review. No bypass for convenience.

## Delivery
- Build one artifact and promote the same one through environments; don't rebuild per environment.
- Deploy to staging automatically; production by a deliberate step or automatically behind health checks, as the team prefers.
- Configuration and secrets come from the environment's secret store, never the repository or the logs.
- Every deploy records what version went where.

## Security of the pipeline itself
- Least privilege for tokens; no long-lived credentials where short-lived ones are available.
- Pin third-party actions and images to a version or digest.
- Code from forks runs without secrets.
- Never print secrets; mask them.

## When it fails
Read the first error, not the last. Reproduce locally with the same command. If it fails only in CI, compare versions, environment and ordering.

## When a tool you need is missing
Reading pipeline runs needs access to the repository host. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → GitHub, or the gh sign-in), and what you did instead. A check that wasn't run is reported as not run.
