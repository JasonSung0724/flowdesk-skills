---
name: product-spec
description: "Write a product spec: the problem, who has it, testable acceptance criteria and what is out of scope. Use when a request needs to become something a team can design, build and test."
---

# Product spec

The spec answers *what* and *why*. It never says *how*: that belongs to design and engineering.

## Before writing
- Who is this for, and what are they trying to get done? Name a real kind of user, not "users".
- What hurts today? What do they do instead? Look for evidence: a ticket, a number, a quote.
- What does success look like, in a way that could be observed or measured?
- If any of these is unknown, ask one concrete question with options and a recommendation. Never invent a requirement.

## Shape
1. **Problem**: two or three sentences. No solution in it.
2. **Users and situation**: who, when, how often.
3. **Goal and measure**: what changes for them; how we would know.
4. **Acceptance criteria**: numbered (AC-1, AC-2…), each a statement someone can check without asking the author.
5. **Out of scope**: what this version deliberately leaves out, and what can wait.
6. **Open questions**: what is undecided and who decides.

## Acceptance criteria that work
- One behaviour each. Observable from outside: "Given a signed-out visitor, opening /account shows the sign-in page", not "auth works properly".
- Cover the unhappy paths: invalid input, no permission, empty data, the limit, the failure of something it depends on.
- Use real examples and numbers ("up to 50 items", "within 2 seconds on a typical connection").
- No design or implementation words: no button colours, no table names.

## Keep the first version small
List everything wanted, then cut to what solves the core problem. Say what was cut and why. A small thing shipped teaches more than a large thing planned.

## Check
Could QA write test cases from the criteria alone? Could a designer start without a meeting? Would someone outside the project understand the problem paragraph? If not, it isn't done.
