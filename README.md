# Flowdesk Skills

The public skill library for Flowdesk. Each skill is a folder with a `SKILL.md` in the open Agent Skills format, so it also works in Claude Code and other agents that read that format.

Flowdesk reads `index.json` from this repository and shows the skills under **Settings → Skills → Library**. Installing one copies its folder into your workspace's Skill Center, where it is yours to edit.

## Skills

| Skill | For |
|---|---|
| `ui-ux-design` | Designing or reviewing a screen so it is clear, calm and usable |
| `plan-before-building` | Turning a request into a short, checkable plan |
| `surgical-changes` | Keeping a change limited to what was asked |
| `test-first` | Writing the failing test before the code |
| `systematic-debugging` | Finding the real cause before changing code |
| `code-review` | Reviewing a change, and receiving a review |
| `verify-before-done` | Proving work is complete before saying so |
| `finish-a-branch` | Clean commits and the right way to land them |
| `write-a-spec` | Specifications others can build on |
| `triage-inbox` | Sorting incoming items into decisions |
| `clear-updates` | Status updates and replies understood in one pass |
| `meeting-notes-to-actions` | Decisions, owners and open questions from notes |
| `research-brief` | A sourced, decision-ready answer |

## Use without Flowdesk

Copy a skill's folder into `~/.claude/skills/` (or your project's `.claude/skills/`).

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Every skill is reviewed before it is merged.

## Credits

These skills are written for this library. Their ideas owe much to well-known community work, in particular [obra/superpowers](https://github.com/obra/superpowers), [anthropics/skills](https://github.com/anthropics/skills) and the coding guidelines drawn from Andrej Karpathy's observations.

## License

MIT. See [LICENSE](LICENSE).
