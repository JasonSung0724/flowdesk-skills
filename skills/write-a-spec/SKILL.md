---
name: write-a-spec
description: "Write or update a specification others will build on: what a part does, its interface and its rules. Use when work defines a contract, a data model or a design that later work depends on."
---

# Write a spec

A spec is for the next person who has to build on this without asking you. Write only what they need.

## When it is worth it
The work settles something lasting: an interface between parts, a data model, a workflow, a decision with trade-offs. A bug fix or a small script needs no spec.

## Shape
- **Purpose**: the problem and who has it, in a few sentences.
- **Behavior**: what it does, as rules and examples. Cover the edges: empty, invalid, failure, limits.
- **Interface**: inputs, outputs, errors, names and types. Precise enough to code against.
- **Data**: what is stored, where, and what must stay true.
- **Decisions**: what was chosen, what was rejected and why.
- **Out of scope**: what it deliberately does not do.
- **Open questions**: what is still undecided, and who decides.

## Writing it
- Plain, specific language. "Returns 404 when the id is unknown", not "handles errors gracefully".
- Examples beat descriptions: show a request and its response, a row before and after.
- State facts in the present tense. Keep history and discussion out; link to it.
- One source of truth: update the existing spec in place rather than writing another. Remove what is no longer true.

## Keeping it honest
A spec that disagrees with the code is worse than none. When the behavior changes, the spec changes in the same piece of work.
