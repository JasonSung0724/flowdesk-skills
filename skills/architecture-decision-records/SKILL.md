---
name: architecture-decision-records
description: "Record a significant technical decision: the context, the options, the choice and its consequences. Use when choosing between approaches that will be costly to reverse, or when someone will later ask 'why is it like this?'."
---

# Architecture decision records

A decision record is a short note that saves a future argument. Write one when the choice is hard to reverse, affects several people, or was genuinely contested.

## Format
Keep each record to about a page, numbered, in the repository (`docs/decisions/0007-use-postgres-for-search.md`).

- **Title**: the decision, as a statement.
- **Status**: proposed, accepted, superseded by NNNN.
- **Date**.
- **Context**: the situation and forces at play: requirements, constraints, what hurts now. Facts, not the answer.
- **Options considered**: two to four real alternatives, each with honest pros and cons. Include "do nothing".
- **Decision**: what was chosen and the deciding reasons.
- **Consequences**: what becomes easier, what becomes harder, what must now be done, and what would make us revisit this.

## Writing a good one
- Capture *why*. The what is visible in the code; the reasoning is not.
- Be fair to the rejected options: write them so their advocates would agree.
- State assumptions and what is unknown. A decision made under uncertainty says so.
- Name the trade-off explicitly. Every real decision gives something up.

## Rules
- Records are not edited after acceptance. When a decision changes, write a new record that supersedes the old and link both ways.
- One decision per record.
- Small decisions don't need one. A sentence in the commit or the design doc is enough.

## Deciding well
Before recording: is this the simplest option that meets the requirements? Can the decision be deferred until more is known, or made reversible? What is the cost of being wrong?
