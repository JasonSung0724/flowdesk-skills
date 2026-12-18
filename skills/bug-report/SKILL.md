---
name: bug-report
description: "Write a bug report that can be acted on without a conversation, or turn a vague complaint into one. Use when filing a defect, sending work back with a failure, or triaging 'it doesn't work'."
---

# Bug report

A good report lets someone reproduce the problem in a minute. Anything less starts a thread.

## Before writing
- Reproduce it. Find the smallest set of steps that triggers it, and whether it happens every time.
- Narrow it: which input, which account, which browser or version, since when?
- Check it isn't already reported.

## The report
- **Title**: what is wrong and where, specific enough to search for. "Checkout total ignores the discount code after changing quantity", not "Checkout broken".
- **Environment**: version or commit, platform, browser, account or role, relevant data.
- **Steps to reproduce**: numbered, exact, from a known starting point.
- **Expected**: what should have happened, and why you think so (the spec, the previous behaviour).
- **Actual**: what happened, with the exact error text.
- **Evidence**: screenshot or recording, logs, request and response, the failing test.
- **Frequency**: always, sometimes (how often), once.
- **Impact**: who is affected and how badly; any workaround.

## Severity, honestly
- **Critical**: data loss, security, the product unusable, no workaround.
- **High**: a main function broken, or a painful workaround.
- **Medium**: partly broken, reasonable workaround.
- **Low**: cosmetic or rare.
Severity is about impact, not about how annoyed anyone is.

## Style
One problem per report. Facts, not guesses about the cause: if you have a theory, label it as one. No blame. Remove secrets and personal data from logs and screenshots.

## From a vague complaint
Ask: what were you trying to do, what did you do, what did you see, what did you expect? Then reproduce it yourself before filing.

## When a tool you need is missing
Reproducing in the app needs a browser tool; filing needs the tracker. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Playwright, and Jira, Linear or GitHub), and what you did instead. A check that wasn't run is reported as not run.
