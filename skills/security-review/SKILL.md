---
name: security-review
description: "Review code or a design for security weaknesses: injection, broken access control, secrets, unsafe data handling. Use before merging or releasing changes that touch input, auth, data, files or dependencies."
---

# Security review

Think like someone trying to misuse the change. Start where untrusted data enters and follow it.

## Scope first
What changed? New endpoints, inputs, file handling, auth logic, queries, dependencies, configuration. Review those before anything else.

## Checklist
**Access control** (the most common serious flaw)
- Is every endpoint and action authenticated where it should be?
- Is authorization checked for the specific object, on the server? Try another user's id.
- Can a normal user reach admin functions, or raise their own privileges by sending extra fields?

**Injection**
- SQL and other queries built with parameters, never string joining.
- No user input in shell commands, file paths, templates, or `eval`.
- Output escaped for its context (HTML, attribute, URL, script) to prevent cross-site scripting.
- Paths confined to the intended directory; no `..` escapes.

**Authentication and sessions**
- Passwords hashed with a slow, salted algorithm; never logged or returned.
- Tokens random, expiring, revocable, and sent only over TLS. Cookies marked secure, http-only, same-site.
- Rate limiting on sign-in, reset and other guessable flows. Reset and invite links single-use and short-lived.
- State-changing requests protected against cross-site request forgery.

**Secrets and data**
- No keys, tokens or passwords in code, config files, logs, errors or URLs.
- Personal and sensitive data: minimum collected, encrypted in transit and at rest where required, never in logs.
- Errors reveal nothing internal.

**Requests the server makes**
- User-supplied URLs validated and restricted, so the server can't be pointed at internal addresses.
- Uploads: type, size and name checked; stored outside the web root; never executed.

**Dependencies and configuration**
- New packages are real, maintained and free of known vulnerabilities.
- Debug modes off, default credentials gone, permissive cross-origin rules justified, security headers set.

## Report
For each finding: severity (critical, high, medium, low), where, how it could be exploited in a sentence, and the fix. Lead with what must change before release. Say what was reviewed and what was not. Never include working exploit code or real secrets in the report.

## When a tool you need is missing
Dependency and secret scans need the ecosystem's audit tools on the command line. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (installed in the project or on this machine), and what you did instead. A check that wasn't run is reported as not run.
