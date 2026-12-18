---
name: user-flows
description: "Map how a person gets a job done step by step, with every screen and state on the way. Use before designing or building a multi-step feature, or when a flow feels confusing."
---

# User flows

A flow is the path a person takes to finish one job. Draw the path before the screens.

## 1. Name the job and the entry points
"Invite a teammate", not "team settings". Where do people start from: a link in an email, a button, a notification, a first run?

## 2. Write the happy path as steps
Each step: what the person sees, what they do, what the system does in reply. Count the steps and decisions; every one costs something. Remove or merge what you can, and defer what isn't needed yet (ask for it later, default it, infer it).

## 3. Add the branches
At every step ask what else can happen:
- They have nothing yet (empty). It is loading. It failed. They lack permission.
- They entered something invalid. They changed their mind (back, cancel, close the window).
- They leave and return later. They do it twice. They are on a small screen or offline.
- The job partly succeeded.
Each branch needs an answer: what they see and how they get back on the path.

## 4. Check the seams
- Does each screen say where they are, what happens next and how to leave?
- Is progress kept when they go back?
- Is the result of the last step visible on the next one?
- Does the end confirm what happened and offer the natural next thing?

## Writing it down
A numbered list per flow is enough; a simple diagram (Mermaid) when there are real branches. For each screen list its states. Give the exact words for titles, buttons and errors.

## Review
Walk it as a first-time user, then as someone in a hurry who has done it fifty times. Both should be comfortable.

## When a tool you need is missing
Reading existing designs needs access to the design files. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Figma), and what you did instead. A check that wasn't run is reported as not run.
