---
name: ui-ux-design
description: "Design or review a screen, flow or component so it is clear, calm and usable. Use when building new UI, restyling an existing one, or when the user says something looks off, crowded or confusing."
---

# UI/UX design

Design for the person using the screen, in the order they will read it. Decide what the screen is for before deciding how it looks.

## Before drawing anything
1. Say in one sentence what the person came here to do. If there are two jobs, there are two screens (or one primary job and one secondary).
2. List what they need to see to do it, most important first. Everything else is a candidate for removal or a second level.
3. Look at how the product already does similar things: its spacing, type scale, colors, components. Reuse them. A new pattern needs a reason.

## Layout and hierarchy
- One primary action per view. It is the most prominent control; secondary actions are quieter; destructive ones are quiet and apart.
- Group by meaning, separate groups with space before reaching for lines or boxes. Related things sit closer than unrelated things.
- Use a small set of spacing steps (for example 4, 8, 12, 16, 24, 32) and a small type scale. Don't invent in-between values.
- Align to a few edges. Ragged edges read as clutter.
- Size and weight show importance. Color is for state (error, warning, success, selected), not decoration.
- Design the narrow layout as well as the wide one: decide what stacks, what hides, what stays.

## Every state, not only the happy one
For each view, design: empty (what to do first), loading, partial, error (what went wrong and what to do), success, disabled (and why), long text and long lists, and no permission.

## Words
- Label controls with what they do ("Save changes", not "OK"). Use the user's words, not the system's.
- Be short. One line of help where it prevents a mistake; no paragraphs of onboarding.
- Sentence case. No exclamation marks for routine things. Error messages say what happened and what to do next.
- Be consistent: one name per thing, everywhere.

## Interaction
- Feedback for every action within a moment: pressed, in progress, done or failed.
- Make the destructive thing hard to do by accident and easy to undo. Prefer undo to confirmation dialogs.
- Keyboard works: logical tab order, visible focus, Return and Escape do the expected thing.
- Don't move things the person is about to click. Avoid layout shift.

## Accessibility (check, don't assume)
- Text contrast at least 4.5:1 (3:1 for large text and icons that carry meaning).
- Hit targets at least 24×24 points, 44×44 on touch.
- Never color alone: pair it with an icon, text or shape.
- Images and icon buttons have a text alternative. Respect reduced motion.

## Reviewing an existing screen
Look at it (a screenshot, not the code) and answer: What is this for? Where does the eye go first, and is that the right place? What can be removed? Which states are missing? What is inconsistent with the rest of the product? Report findings in that order, each with the concrete change.

## Before calling it done
Render it and look. Check the narrow width, the empty state, the longest realistic content, and dark or light mode if both exist. If you could not look at it, say so.

## When a tool you need is missing
Looking at the rendered screen needs a browser or a screenshot tool. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Playwright, turned on for this role or project; for designs, Figma), and what you did instead. A check that wasn't run is reported as not run.
