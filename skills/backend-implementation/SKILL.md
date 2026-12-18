---
name: backend-implementation
description: "Build server-side features well: layering, validation, transactions, authorization, tests. Use when implementing or reviewing endpoints, services, background jobs or business rules."
---

# Backend implementation

## Shape the code
- Keep three concerns apart: the edge (parse, validate, authenticate, shape the response), the rules (what the business says), and storage (queries). Rules should be testable without HTTP or a database.
- Follow the project's existing structure and libraries before bringing your own.
- Build to the agreed contract. If the contract is wrong, raise it; don't quietly diverge.

## At the boundary
- Validate everything that comes in: type, length, range, allowed values. Reject unknown or oversized input.
- Authenticate, then authorize for the specific object: "may this user touch this order?", not only "is someone signed in?".
- Never build queries, shell commands or paths by joining strings with input: use parameters.
- Return only the fields the caller should see.

## Correctness under real conditions
- Wrap changes that must succeed together in one transaction; keep transactions short and free of network calls.
- Assume retries and duplicates: make writes idempotent (unique constraints, idempotency keys).
- Assume concurrency: use constraints, row locks or version checks instead of read-then-write.
- Every outgoing call has a timeout, and a decision about what happens when it fails. Retry only what is safe to repeat, with backoff.
- Slow or unreliable work goes to a background job that can be retried and resumed.

## Performance basics
- No queries inside loops: fetch in one go.
- Paginate every list. Select only what is needed. Check the plan for new queries on large tables.
- Cache only with a clear rule for when it is invalidated.

## Operability
- Log events with context (request id, user, object ids), never secrets or personal data.
- Errors are handled where something can be done about them; elsewhere they propagate with context. No silent catch.
- Configuration and secrets come from the environment, never the code.

## Tests
Unit-test the rules, including edge and failure cases. Test each endpoint through its real interface for success, invalid input, unauthenticated and forbidden. Run build, linter and tests before calling it done.
