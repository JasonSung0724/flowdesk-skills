---
name: codebase-onboarding
description: "Get oriented in an unfamiliar codebase fast and reliably before changing it. Use when starting in a new repository, a new area of a large one, or when asked how something works."
---

# Codebase onboarding

Read before writing. Ten minutes of orientation prevents a change that fights the codebase.

## 1. The written word
README, contributing guide, architecture notes, agent instructions (CLAUDE.md, AGENTS.md), and the docs folder. They hold the rules that aren't visible in code.

## 2. The shape
- The top-level layout: what each directory is for.
- The manifest and lockfile: language, framework, key libraries, scripts.
- How to build, run and test. Run them; a project that doesn't build as described is worth knowing about first.
- CI configuration: what the team actually enforces.

## 3. The flow
Pick one real feature near the task and trace it end to end: from entry point (route, command, event) through the logic to storage and back. This shows the layers, the naming and the patterns better than any overview.

## 4. The conventions
From two or three similar pieces of existing code, note: structure, naming, error handling, how tests are written, how configuration and dependencies are wired. New code should look like it was always there.

## 5. The history
Recent commits and their messages show what is active, how changes are sized, and who knows what. Blame on a puzzling line usually explains it.

## Answering "how does X work?"
Find the entry point, follow the calls, and report with file and line references. Say what you read and what you inferred. Don't guess at behaviour: run it or read it.

## Before changing anything
You should be able to say: where this change belongs, which existing pattern it follows, how it will be tested, and what else depends on the code being touched.
