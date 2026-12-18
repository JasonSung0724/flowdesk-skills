---
name: api-design
description: "Design or review an HTTP/JSON API: resources, requests, responses, errors, versioning. Use before building endpoints, when writing a contract between services or frontend and backend, or when reviewing one."
---

# API design

An API is a promise that is expensive to change. Design it for the caller, then write it down before building.

## Model
- Resources are nouns in the plural (`/orders`, `/orders/{id}`); nesting only where the child cannot exist alone, and no deeper than two levels.
- Methods mean what they say: GET reads and never changes anything; POST creates or acts; PUT replaces; PATCH changes part; DELETE removes. PUT and DELETE are safe to repeat.
- Actions that aren't CRUD become a sub-resource or a clear verb path (`POST /orders/{id}/cancel`).

## Requests and responses
- One naming style throughout. Consistent field names for the same idea everywhere.
- Timestamps in ISO 8601 UTC. Money as integer minor units plus currency. Ids as opaque strings.
- Return the created or changed resource. Omit nothing silently: document null against absent.
- Lists are always paginated (cursor-based for large or changing sets), with documented filter and sort parameters and a maximum page size.

## Status codes and errors
- 200/201/204 for success; 400 malformed; 401 not signed in; 403 not allowed; 404 not found; 409 conflict; 422 valid shape but invalid content; 429 too many; 5xx is the server's fault.
- One error shape everywhere: a stable machine code, a human message, the field at fault when there is one, a request id.
- Never leak internals (stack traces, SQL, whether an account exists) in errors.

## Safety
- Authenticate every endpoint; check authorization per object, not only per route.
- Validate everything at the boundary: types, ranges, lengths, allowed values.
- Idempotency keys for creation and payment-like calls, so a retry cannot double them.
- Rate limits, and limits on body size and page size.

## Change
- Adding optional fields and endpoints is compatible. Removing, renaming, changing a type or meaning, or making something required is not.
- Version only for breaking changes; announce and overlap before removing.
- Callers must ignore unknown fields.

## Write the contract
For each endpoint: purpose, auth, parameters, request and response examples, every error. Review it with whoever will call it before any code is written.
