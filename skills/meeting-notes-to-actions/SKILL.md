---
name: meeting-notes-to-actions
description: "Turn meeting notes, a transcript or a long thread into decisions and action items. Use after a meeting or discussion when someone needs to know what was agreed and who does what."
---

# Meeting notes to actions

People want three things from a meeting: what was decided, who does what by when, and what is still open.

## Output
**Decisions**
- Each one stated as a fact, with the reason in a clause when it matters.

**Actions**
- Owner — what — by when. One owner per action. If no owner or date was named, write "owner?" or "date?" rather than inventing one.

**Open questions**
- What was raised but not settled, and who is expected to settle it.

**Context** (only if needed)
- Two or three lines for someone who was not there.

## Rules
- Report what was said, not what would have been sensible. Don't fill gaps with guesses.
- Attribute decisions and commitments to the people who made them.
- Merge repeated discussion into its conclusion. Leave out small talk and the path taken to get there.
- Keep quotes for wording that matters (a commitment, a number, a name).
- If the notes contradict themselves, point it out.

## Follow-through
Offer to file the actions as tasks with owners and dates, and to draft the summary message. Don't send or create anything in another tool without being asked.

## When you can't reach the source
Before starting, look at which tools you actually have for the notes, documents and the task tracker. If the one this request needs is missing or fails, stop and tell the user at once: don't answer from memory, and don't quietly do less. Say three things:
1. **What is missing**: the service by name ("I have no connection to Gmail").
2. **Where to set it up**:
   - Gmail, Google Calendar, Google Drive: connect them in the Claude account (claude.ai → Settings → Connectors). In Flowdesk, also turn on Settings → Connections → Claude Code and Codex → "Also load their own connections", then start a new session. These work with Claude, not Codex.
   - Notion, Slack, Jira, Linear: in Flowdesk, Settings → Connections, signed in and turned on for this role or project.
   - Connected but failing (sign-in expired, permission denied, rate limited): quote the error and say which service to sign in to again.
3. **What you can do meanwhile**: offer to work from content the user pastes or a file they point to.
