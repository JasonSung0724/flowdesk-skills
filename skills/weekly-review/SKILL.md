---
name: weekly-review
description: "Review the week and plan the next: what got done, what slipped, what matters now. Use at the end or start of a week, or when the task list feels out of control."
---

# Weekly review

A regular look at everything, so that day-to-day choices are made from a list that can be trusted.

## 1. Collect
Gather loose ends from everywhere they hide: inboxes, chat, notes, meeting notes, open tabs, the things only remembered. Each becomes a task, a calendar entry, or is dropped.

## 2. Look back
- What was finished? Say it as outcomes.
- What was planned but didn't happen, and why: too big, blocked, not important after all, or displaced by something urgent?
- What came up unplanned?
- What is waiting on someone else? Follow up or set a date to.

## 3. Clean the list
- Close what is done. Delete what will never be done; be honest.
- Rewrite vague items as a next concrete action ("Call the landlord about the lease", not "Lease").
- Split what is too big to start.
- Check dates: move the ones that are fiction.

## 4. Look ahead
- Calendar for the next two weeks: deadlines, meetings needing preparation, days with no room.
- The two or three outcomes that would make the week a success. Not ten.
- Give each a time. What isn't scheduled tends not to happen.
- Leave slack: a full plan fails on Tuesday.

## 5. Write the summary
Short:
- **Done**: the outcomes.
- **Slipped**: what and the new plan.
- **Next week**: the few priorities.
- **Waiting on**: who, for what.
- **Needs a decision**: anything only the user can decide.

## Rules
Report what is true, not what sounds good. Don't reschedule, close or message on the user's behalf without being asked: propose, then act on approval.

## When you can't reach the source
Before starting, look at which tools you actually have for tasks, calendar, mail and chat. If the one this request needs is missing or fails, stop and tell the user at once: don't answer from memory, and don't quietly do less. Say three things:
1. **What is missing**: the service by name ("I have no connection to Gmail").
2. **Where to set it up**:
   - Gmail, Google Calendar, Google Drive: connect them in the Claude account (claude.ai → Settings → Connectors). In Flowdesk, also turn on Settings → Connections → Claude Code and Codex → "Also load their own connections", then start a new session. These work with Claude, not Codex.
   - Slack, Jira, Linear, Notion: in Flowdesk, Settings → Connections, signed in and turned on for this role or project.
   - Connected but failing (sign-in expired, permission denied, rate limited): quote the error and say which service to sign in to again.
3. **What you can do meanwhile**: offer to work from content the user pastes or a file they point to.
