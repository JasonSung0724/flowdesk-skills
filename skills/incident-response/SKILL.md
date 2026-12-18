---
name: incident-response
description: "Handle a production incident: stabilize, communicate, find the cause, and learn from it. Use when something is broken for users, and afterwards for the write-up."
---

# Incident response

Restore service first. Understanding the cause comes second; improving the system comes after.

## 1. Recognize and declare
If users are affected, say so out loud and early. Name one person who coordinates. Note the start time and open a timeline.

## 2. Assess
What is broken, for whom, how badly, since when? What changed just before: a deploy, a configuration change, a migration, a traffic spike, a dependency?

## 3. Stabilize
Prefer the fastest safe action over the most elegant:
- Roll back the last change.
- Turn off the feature flag.
- Scale up, restart, fail over, shed load.
Change one thing at a time and watch the effect. Don't make risky or irreversible changes under pressure without a second pair of eyes and the owner's agreement. Preserve evidence (logs, a dump) before restarting when that is cheap.

## 4. Communicate
Short updates at a steady rhythm to those affected: what is known, the impact, what is being done, when the next update comes. Honest about uncertainty. No blame, no speculation presented as fact.

## 5. Resolve
Confirm with the same signals that showed the problem. Keep watching. Say clearly that it is over.

## 6. Learn
Within a few days, write it up, blamelessly:
- **Summary**: what happened and the impact, in plain words.
- **Timeline**: the key moments with times.
- **Cause**: the technical cause and the conditions that allowed it. Keep asking why until you reach something changeable in the system or the process.
- **What went well and what didn't**: detection, response, tooling.
- **Actions**: specific, owned, dated. Few and done beats many and forgotten.

People acted on what they knew at the time. The question is never "who", always "what made this possible, and what would have caught it sooner?"

## When a tool you need is missing
Reading production signals needs access to monitoring, logs and the deploy platform. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Sentry, Datadog, Grafana, PagerDuty, and the platform's connection or command-line sign-in), and what you did instead. A check that wasn't run is reported as not run.
