# Flowdesk Skills

The public skill library for Flowdesk. Each skill is a folder with a `SKILL.md` in the open Agent Skills format, so it also works in Claude Code and other agents that read that format.

Flowdesk reads `index.json` from this repository and shows the skills under **Settings → Skills → Library**. Installing one copies its folder into your workspace's Skill Center, where it is yours to edit.

## Skills

### Product

| Skill | For |
|---|---|
| `product-spec` | Write a product spec: the problem, who has it, testable acceptance criteria and what is out of scope |
| `scope-and-prioritize` | Decide what to do first and what to leave out when there is more wanted than can be done |

### Design

| Skill | For |
|---|---|
| `accessibility` | Make an interface usable with a keyboard, a screen reader, low vision and reduced motion, and audit an existing one |
| `design-system` | Create, extend or apply a design system: tokens, components and their rules |
| `ui-ux-design` | Design or review a screen, flow or component so it is clear, calm and usable |
| `user-flows` | Map how a person gets a job done step by step, with every screen and state on the way |
| `ux-copy` | Write the words in an interface: labels, buttons, empty states, errors, confirmations |

### Development

| Skill | For |
|---|---|
| `api-design` | Design or review an HTTP/JSON API: resources, requests, responses, errors, versioning |
| `architecture-decision-records` | Record a significant technical decision: the context, the options, the choice and its consequences |
| `backend-implementation` | Build server-side features well: layering, validation, transactions, authorization, tests |
| `codebase-onboarding` | Get oriented in an unfamiliar codebase fast and reliably before changing it |
| `data-modeling` | Design a database schema: entities, relationships, constraints, indexes |
| `database-migrations` | Change a database schema or backfill data safely, without downtime or data loss |
| `dependency-upgrades` | Add, upgrade or audit third-party dependencies safely |
| `documentation` | Write documentation people can use: READMEs, how-to guides, references, explanations, code comments |
| `error-handling` | Handle failures deliberately: what to catch, what to surface, what to log, when to retry |
| `finish-a-branch` | Wrap up finished work on a branch: clean commits, a clear description, and the right way to land it |
| `frontend-implementation` | Build user interfaces well: component structure, state, data fetching, every UI state, performance |
| `git-workflow` | Use Git cleanly in a team: branches, commits, syncing, resolving conflicts, undoing mistakes |
| `performance-profiling` | Find and fix what makes something slow or heavy, by measuring |
| `plan-before-building` | Turn a request into a short, checkable plan before writing code |
| `refactoring` | Improve the structure of working code without changing what it does |
| `surgical-changes` | Keep a change limited to what was asked, in the style of the code around it |
| `systematic-debugging` | Find the real cause of a bug, test failure or unexpected behavior before changing code |
| `write-a-spec` | Write or update a specification others will build on: what a part does, its interface and its rules |

### Quality

| Skill | For |
|---|---|
| `bug-report` | Write a bug report that can be acted on without a conversation, or turn a vague complaint into one |
| `code-review` | Review a diff, branch or pull request for correctness, risk and clarity, or prepare your own change for review |
| `e2e-testing` | Write and maintain reliable end-to-end tests that drive a real app through its UI |
| `test-first` | Write the failing test before the code |
| `test-plan` | Plan what to test for a feature or change, derived from its requirements and risks |
| `verify-before-done` | Prove that work is complete before saying so |

### Security

| Skill | For |
|---|---|
| `security-review` | Review code or a design for security weaknesses: injection, broken access control, secrets, unsafe data handling |
| `threat-modeling` | Think through how a system or feature could be attacked before building it, and decide what to do about it |

### Operations

| Skill | For |
|---|---|
| `ci-pipeline` | Set up or improve continuous integration and delivery: what runs on each change, in what order, and how to keep it fast and trustworthy |
| `incident-response` | Handle a production incident: stabilize, communicate, find the cause, and learn from it |
| `observability` | Make a running system understandable from outside: logs, metrics, traces, alerts |
| `release-checklist` | Take a change to production safely: preparation, rollout, verification and rollback |

### Daily work

| Skill | For |
|---|---|
| `clear-updates` | Write a status update, a reply or a handoff note that the reader understands in one pass |
| `email-drafting` | Draft an email or message that gets read and answered |
| `meeting-notes-to-actions` | Turn meeting notes, a transcript or a long thread into decisions and action items |
| `research-brief` | Research a question across several sources and report a sourced, decision-ready answer |
| `task-breakdown` | Break a large or vague piece of work into small, concrete tasks that can be started and finished |
| `triage-inbox` | Sort a pile of incoming items (messages, tickets, emails, notifications) into what needs action, by whom and when |
| `weekly-review` | Review the week and plan the next: what got done, what slipped, what matters now |

### Other

| Skill | For |
|---|---|
| `writing-skills` | Write or improve an agent skill (a SKILL.md) so agents load it at the right moment and follow it well |

## Use without Flowdesk

Copy a skill's folder into `~/.claude/skills/` (or your project's `.claude/skills/`).

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Every skill is reviewed before it is merged.

## Credits

These skills are written for this library. Their ideas owe much to well-known community work, in particular [obra/superpowers](https://github.com/obra/superpowers), [anthropics/skills](https://github.com/anthropics/skills) and the coding guidelines drawn from Andrej Karpathy's observations.

## License

MIT. See [LICENSE](LICENSE).
