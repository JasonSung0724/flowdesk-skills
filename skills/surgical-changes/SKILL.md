---
name: surgical-changes
description: "Keep a change limited to what was asked, in the style of the code around it. Use whenever editing an existing codebase."
---

# Surgical changes

Every changed line should trace back to the request.

## Do
- Match the existing style, naming and structure, even where you would have done it differently.
- Reuse what is there: look for an existing helper before writing one.
- Remove what your own change made unused (imports, variables, functions).
- Write the simplest code that solves the problem. If it could be half as long, make it so.

## Don't
- Don't "improve" nearby code, comments or formatting.
- Don't refactor what isn't broken, or rename things in passing.
- Don't add options, abstractions or error handling for cases that can't happen.
- Don't delete pre-existing dead code or fix unrelated bugs: mention them instead.

## When unsure
State the assumption. If a simpler approach exists than the one asked for, say so before building. If something is unclear, stop and ask rather than guess silently.

## Check
Read your own diff before handing it over. For each hunk: was this asked for, or needed by something that was? If not, take it out.
