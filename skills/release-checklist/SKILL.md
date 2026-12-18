---
name: release-checklist
description: "Take a change to production safely: preparation, rollout, verification and rollback. Use when planning or performing a release or deploy."
---

# Release checklist

A release is planned before it starts. Never run production-affecting steps without the owner's explicit go-ahead.

## Before
- **What is shipping**: the exact commits, and the changes in plain words. Nothing unexpected in the diff since the last release.
- **Ready**: reviewed, tests and CI green on the commit being released, tested in an environment like production.
- **Data**: migrations reviewed, backward compatible with the running version, tried on realistic data, with an estimate of duration and locks. Backup confirmed.
- **Configuration**: new environment variables, secrets, flags and permissions exist in production.
- **Order**: when several services ship, which goes first so each step stays compatible (usually the provider before the consumer).
- **Rollback**: the exact steps, how long they take, and what cannot be undone (a destructive migration, a sent email).
- **People**: who needs to know, and a time when someone can watch it. Not before a weekend or a holiday.

## During
- Roll out gradually where possible: a canary or a small percentage first, or behind a flag that is off.
- Watch error rates, latency and logs as it goes out.
- Stop at the first unexplained signal. Roll back first, investigate after.

## After
- Smoke-test the main journeys and the changed feature in production.
- Compare key metrics with before: errors, response times, queue depth, business numbers.
- Keep watching for a while proportional to the risk.
- Record what shipped, when, what was checked, and any follow-ups.
- Clean up: remove old flags and dead code in a later release.

## Rollback criteria
Decide in advance what triggers it (an error rate, a failed smoke test, a broken key flow). When triggered, don't debate: roll back.

## When a tool you need is missing
Releasing needs access to the repository host and the deploy platform. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → GitHub and the platform, or their command-line sign-in), and what you did instead. A check that wasn't run is reported as not run.
