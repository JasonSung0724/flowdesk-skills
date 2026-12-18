---
name: documentation
description: "Write documentation people can use: READMEs, how-to guides, references, explanations, code comments. Use when documenting a project or feature, or when existing docs are missing, stale or confusing."
---

# Documentation

Write for a specific reader with a specific need. Most bad documentation mixes several kinds.

## Four kinds, kept apart
- **Tutorial**: a first success for a newcomer, step by step, nothing optional.
- **How-to**: steps for one task, for someone who knows the basics.
- **Reference**: complete, accurate, dry: every option, parameter, error.
- **Explanation**: why it is built this way, the trade-offs, the background.

## A README that works
1. What it is and who it is for, in two sentences.
2. The quickest path to running it: prerequisites, install, one command, expected result.
3. The most common uses, with examples.
4. Where to go next: docs, contributing, licence.
Put it in that order. Nobody reads the history first.

## Writing
- Lead with the answer. Examples before theory; real, runnable, copy-pasteable ones.
- Short sentences, plain words, present tense, "you".
- One term per thing. Define what the reader may not know.
- Show the expected output, and the usual errors with their fixes.
- Headings that say what the section answers, so it can be skimmed.

## Comments in code
Explain *why*, not *what*: the constraint, the non-obvious decision, the trap. Delete comments that repeat the code. Public interfaces get a short description of purpose, parameters, return and errors.

## Keeping it true
- Docs change in the same piece of work as the behaviour.
- Keep them next to the code so they are found and reviewed.
- Test the instructions on a clean machine, or have someone new follow them.
- Remove what is no longer true. Wrong documentation is worse than none.
