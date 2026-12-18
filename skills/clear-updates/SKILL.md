---
name: clear-updates
description: "Write a status update, a reply or a handoff note that the reader understands in one pass. Use for progress reports, answers to stakeholders, summaries of finished work and messages written on the user's behalf."
---

# Clear updates

The reader is busy and has not been following along. Give them what they need first.

## Structure
1. **The point, first.** The answer, the decision, or the state: "Shipped", "Blocked on X", "Need your call on Y".
2. **What it means for them.** What changed, what they must do, by when.
3. **Only then, the support.** Evidence, details, next steps.

## Status update
- Done: results, not activity ("Login works with company codes", not "worked on login").
- Not done: what, and why.
- Next: the next concrete step and who has it.
- Needs you: decisions or actions, each phrased so it can be answered in a word.

## Replies on someone's behalf
- Match the user's voice and the thread's tone. Short, specific, no filler.
- Answer the question that was asked before adding anything.
- Show the draft and wait for approval before sending, unless told otherwise.

## Style
- Plain words. Define a term the reader may not know, or don't use it.
- Whole sentences. No shorthand the reader has to decode.
- Numbers with units and dates in full ("by Friday 12 June", not "EOW").
- State what is verified and what is assumed. Bad news plainly and early.
- Cut everything the reader would not miss.

## Check
Read it as the recipient with no context. Could they act on this message alone?

## When you can't reach the source
Before starting, look at which tools you actually have for the place the update is sent to. If the one this request needs is missing or fails, stop and tell the user at once: don't answer from memory, and don't quietly do less. Say three things:
1. **What is missing**: the service by name ("I have no connection to Gmail").
2. **Where to set it up**:
   - Gmail, Google Calendar, Google Drive: connect them in the Claude account (claude.ai → Settings → Connectors). In Flowdesk, also turn on Settings → Connections → Claude Code and Codex → "Also load their own connections", then start a new session. These work with Claude, not Codex.
   - Slack, Jira, Linear, Notion: in Flowdesk, Settings → Connections, signed in and turned on for this role or project.
   - Connected but failing (sign-in expired, permission denied, rate limited): quote the error and say which service to sign in to again.
3. **What you can do meanwhile**: offer to work from content the user pastes or a file they point to.
