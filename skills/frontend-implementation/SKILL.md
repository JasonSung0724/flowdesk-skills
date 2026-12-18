---
name: frontend-implementation
description: "Build user interfaces well: component structure, state, data fetching, every UI state, performance. Use when implementing or reviewing screens and components in a web or app frontend."
---

# Frontend implementation

## Before coding
- Read the design or the flow, and the API contract. List every state each screen can be in.
- Look at how the project already does it: its components, styling approach, state and data libraries. Reuse first.

## Components
- Small, with one job. Split when a component does two things or a part repeats.
- Data in through props, changes out through callbacks. Keep components that fetch apart from those that only display.
- Use design tokens and existing components; no one-off colours or spacing.
- Use real semantic elements (button, link, label, heading); they carry keyboard and accessibility behaviour.

## State
- Keep state as close as possible to where it is used; lift only when shared.
- Don't store what can be computed. One source of truth per fact.
- Server data is a cache, not app state: use the project's data layer for fetching, caching and refreshing.
- What should survive a reload or be shareable (filters, tabs, page) belongs in the URL.

## Every state, every time
Loading (skeleton or spinner, without layout jump), empty (what to do first), error (what happened and a way to retry), partial, success, disabled, no permission, long content, slow network, offline where it matters. Forms: validate on blur or submit, show errors next to the field, keep what was typed, prevent double submit.

## Data and effects
- Handle out-of-order responses and cancelled requests; clean up subscriptions and timers.
- Optimistic updates only with a rollback path.
- Never trust the client for security: the server decides. Never put secrets in frontend code. Don't inject unescaped HTML.

## Performance
- Measure before optimizing. Watch bundle size, render counts and what blocks first paint.
- Lazy-load heavy routes and media; give images dimensions; virtualize long lists.
- Avoid layout shift and long tasks on interaction.

## Before done
Run build, linter, type check and tests. Then look at it: narrow and wide, keyboard only, light and dark, slow network, each state. Report what was checked with screenshots or steps.

## When a tool you need is missing
Checking the screens needs a browser tool. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Playwright, turned on for this role or project), and what you did instead. A check that wasn't run is reported as not run.
