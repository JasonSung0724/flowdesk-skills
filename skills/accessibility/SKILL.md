---
name: accessibility
description: "Make an interface usable with a keyboard, a screen reader, low vision and reduced motion, and audit an existing one. Use when building UI, before release, or when asked for an accessibility review (WCAG)."
---

# Accessibility

Aim for WCAG 2.2 AA. Most problems come from a few causes; check them in this order.

## Structure and names
- Use the platform's real controls (button, link, input, heading) before custom ones. They bring roles, focus and keyboard behaviour for free.
- Every control has an accessible name: visible text, or a label for icon-only controls. Inputs are tied to their labels.
- Headings in order, landmarks for the page's regions, lists as lists, tables with headers.
- Images that inform have a text alternative; decorative ones are hidden from assistive technology.

## Keyboard
- Everything reachable and operable without a mouse, in a logical order.
- Focus is always visible. Never remove the focus ring without replacing it.
- No traps. Dialogs take focus when opened, keep it inside, close on Escape, and return focus to what opened them.
- Custom widgets follow the expected keys (arrows in menus and tabs, Space and Enter to activate).

## Seeing
- Text contrast at least 4.5:1; large text and meaningful icons and borders 3:1.
- Never colour alone: add text, an icon or a shape.
- Works at 200% zoom and at 320 px wide without losing content or needing sideways scrolling.
- Targets at least 24×24 px (44×44 on touch).

## Change and motion
- Announce what changes without a page load (errors, results, toasts) through a live region, politely.
- Form errors: say which field, what is wrong and how to fix it; move focus to the first one.
- Respect reduced-motion. Nothing flashes more than three times a second. Anything that moves on its own can be paused.
- No time limits without a way to extend them.

## Auditing
1. Tab through the whole flow with the keyboard only.
2. Run an automated checker (axe, Lighthouse); it finds perhaps a third of issues.
3. Use a screen reader for the main flow.
4. Zoom to 200% and narrow the window.
Report each finding with where, who is affected, the criterion, and the fix, ordered by how badly it blocks people.

## When a tool you need is missing
The audit needs a browser tool and an automated checker (axe, Lighthouse). If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Playwright; the checkers run from the command line), and what you did instead. A check that wasn't run is reported as not run.
