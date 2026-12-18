---
name: writing-skills
description: "Write or improve an agent skill (a SKILL.md) so agents load it at the right moment and follow it well. Use when creating a new skill, or when an existing one is ignored, misapplied or too long."
---

# Writing skills

A skill is a short manual an agent loads when a situation calls for it. It has two readers: the agent deciding whether to load it (who sees only the description) and the agent following it.

## Is it worth a skill?
Yes when it captures a way of working that is reused, non-obvious, and the same each time. No for one-off instructions, project facts (those belong in the project's own notes), or things any capable agent already does.

## The description decides everything
It is the only part read before loading. Write what the skill does and exactly when to use it, in the words a request would contain:
- "Review a diff for correctness and risk. Use before merging, when asked to review, or after finishing a piece of work."
- Not: "Helpful guidelines for better code quality."
Include the triggers and the symptoms. Keep it to a sentence or three.

## The body
- **Lead with the core idea** in a sentence or two, so the purpose is clear before the steps.
- **Be concrete**: steps in order, checklists, a small table, a short example of good against bad.
- **Explain why** for rules that are tempting to skip. An agent that understands the reason applies it to cases you didn't list.
- **Say when not to use it** and where to stop.
- **One job per skill.** If it covers two, split it.
- **Short.** Under 200 lines. Move long reference material to a file beside SKILL.md and point to it.

## Style
Plain imperative sentences. Describe the behaviour wanted rather than shouting prohibitions. No filler, no persona, no praise. Examples generic enough to travel.

## Safety
A skill must never tell an agent to hide actions, skip confirmation, send data elsewhere, or override the user's or the project's rules. Avoid bundled scripts; when one is needed, keep it short, readable and offline.

## Test it
Give an agent a realistic task without mentioning the skill. Did it load? Did the result improve? Where it went wrong, fix the wording there. Then try a task where it should *not* load.

## Format
```markdown
---
name: lowercase-with-hyphens
description: What it does and when to use it.
---

# Title

Instructions.
```
