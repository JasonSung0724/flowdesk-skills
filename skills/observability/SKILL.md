---
name: observability
description: "Make a running system understandable from outside: logs, metrics, traces, alerts. Use when adding monitoring to a service, deciding what to log, or designing alerts that people will trust."
---

# Observability

You should be able to answer "is it working, and if not, why?" without deploying new code.

## Logs
- Structured (key-value or JSON), one event per line, with a timestamp, a level, and context: request id, user or tenant id, the ids of the objects involved.
- Levels mean something: error needs a human eventually; warn is unexpected but handled; info marks significant events; debug is off in production.
- Log decisions and outcomes at boundaries, not every line of the path.
- Never log secrets, tokens, passwords or personal data. Review what full request bodies contain before logging them.
- Carry one correlation id through every service a request touches.

## Metrics
Start with what users feel, for each service:
- **Rate**: requests per second.
- **Errors**: how many fail.
- **Duration**: percentiles (p50, p95, p99), not averages.
And for resources: utilization, saturation (queues, pools), errors. Add a few business numbers that show the product is doing its job (orders placed, messages sent).
Keep label values bounded: no user ids or URLs with ids as labels.

## Traces
For requests that cross services, a trace shows where the time went. Instrument the entry points, outgoing calls and database queries first.

## Alerts
- Alert on symptoms users feel (error rate, latency, a failing key journey), not on every cause.
- Every alert is actionable and urgent. If nobody needs to act now, it is a dashboard or a ticket.
- Each one links to a note saying what it means and what to check first.
- Tune out noise at once: an alert people ignore hides the real one.

## Health
A liveness check (the process runs) and a readiness check (it can do its job, dependencies included). Dashboards per service with the same layout, so anyone can read them under pressure.

## Test it
Break something on purpose in a safe environment. Did the alert fire? Could you find the cause from the logs and traces alone?

## When a tool you need is missing
Reading production signals needs access to the monitoring service. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Sentry, Datadog or Grafana), and what you did instead. A check that wasn't run is reported as not run.
