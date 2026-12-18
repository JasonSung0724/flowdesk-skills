---
name: error-handling
description: "Handle failures deliberately: what to catch, what to surface, what to log, when to retry. Use when writing code that calls anything that can fail, or reviewing how a system behaves when things go wrong."
---

# Error handling

Decide what happens when it fails before deciding it works.

## Sort errors into kinds
- **Expected, the caller's doing**: invalid input, not found, not allowed. Tell them precisely; it is normal flow.
- **Expected, from the world**: network down, timeout, service busy. Retry or degrade.
- **Bugs**: states that should be impossible. Fail loudly, with context, and fix the cause.

## Where to handle
- Catch an error only where something useful can be done: recover, retry, translate, or report at a boundary. Otherwise let it travel upward with added context.
- Never swallow: no empty catch, no log-and-continue as if nothing happened.
- Don't catch everything broadly: it hides bugs and interrupts.
- Validate at the edges so the inside can trust its data.

## Make errors useful
- Messages say what was being done and with what ("loading invoice 4821: timed out after 5 s").
- Keep the original cause when wrapping.
- Distinguish kinds by type or code, never by parsing message text.
- For users: what happened in plain words and what to do next. For logs: everything needed to investigate, without secrets or personal data.

## Calls that leave the process
- Always a timeout.
- Retry only what is safe to repeat, a few times, with exponential backoff and jitter. Never retry a caller's mistake.
- Stop calling something that keeps failing for a while (circuit breaker) rather than piling up.
- Decide the fallback: cached data, a reduced feature, a clear failure.

## Leave things consistent
- Release resources on every path.
- Use transactions or compensating steps so a failure midway doesn't leave half the work done.
- Make operations idempotent so a retry is safe.

## Test the failures
Write tests for the error paths: the dependency that times out, the malformed response, the full disk. They are the paths that run in production at the worst moment.
