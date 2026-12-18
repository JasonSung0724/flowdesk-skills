---
name: plan-before-building
description: "Turn a request into a short, checkable plan before writing code. Use for work that touches several files, has more than one reasonable approach, or would be expensive to redo."
---

# Plan before building

A few minutes of planning is cheaper than a wrong implementation. Skip this for one-line fixes.

## 1. Understand the request
- Restate the goal in a sentence. If two readings are possible, name both and ask, or pick one and say which.
- Find the constraints: existing patterns, the project's rules, what must not change, deadlines.
- Read the code that will be touched before deciding how to change it.

## 2. Choose an approach
- If there is a real choice, lay out two or three options with their costs, and recommend one.
- Prefer the smallest change that fully solves the problem. Nothing speculative.

## 3. Write the plan
Short and concrete:
- **Goal**: what will be true when this is done.
- **Steps**: each one small enough to verify on its own, with the files it touches and how it is checked ("run X, expect Y").
- **Not doing**: what is deliberately out of scope.
- **Risks and open questions**: what could go wrong, what needs the user.

## 4. Execute
- One step at a time; verify each before the next.
- If reality disagrees with the plan, stop and update the plan rather than improvising around it. Tell the user when the change is significant.

## Size it to the task
A paragraph for a small feature; a document only when others will build on it.
