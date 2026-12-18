---
name: design-system
description: "Create, extend or apply a design system: tokens, components and their rules. Use when starting a product's UI foundations, adding a component, or bringing inconsistent screens into line."
---

# Design system

A design system is the set of decisions nobody should have to make twice.

## Start from what exists
Inventory the product before inventing: collect every colour, text size, spacing value, radius, shadow and button variant in use. Group near-duplicates. The system is the smallest set that covers real needs.

## Tokens
- **Colour**: by role, not by hue: background, surface, text (primary, secondary, disabled), border, accent, and states (danger, warning, success). Define light and dark together and check contrast for every pair that meets.
- **Type**: a short scale (five to seven sizes) with weights and line heights. One family unless there is a reason.
- **Space**: one scale (4, 8, 12, 16, 24, 32, 48).
- **Shape and depth**: a few radii, a few elevations.
- **Motion**: two or three durations and one easing.
Name tokens by purpose (`text-secondary`), so a theme can change without renaming.

## Components
For each one write down:
- What it is for, and what to use instead when it isn't right.
- Its parts and variants, kept few. A variant needs a use.
- Every state: default, hover, focus, pressed, disabled, loading, error, selected.
- Behaviour: keyboard, sizing, what happens with long text or no content.
- Accessibility: role, name, focus.

## Rules that keep it alive
- Components use tokens only: no raw values.
- A new component or variant is added when a need shows up three times, not once.
- Change the system and the code together; a system that differs from the product is ignored.
- Remove what nobody uses.

## Applying it to existing screens
Replace raw values with tokens first (no visible change), then swap hand-made controls for components, one area at a time, looking at the result after each.

## When a tool you need is missing
Reading existing designs needs access to the design files. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → Figma), and what you did instead. A check that wasn't run is reported as not run.
