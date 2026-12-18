# Contributing a skill

1. Fork this repository.
2. Add a folder under `skills/` named in lowercase with hyphens (`my-skill`). It needs a `SKILL.md`:

   ```markdown
   ---
   name: my-skill
   description: "What it does and when to use it. Agents read this line to decide whether to load the skill."
   ---

   # My skill

   Instructions: steps, checklists, examples.
   ```

   In Flowdesk, **Settings → Skills → your skill → Show in Finder** gives you the folder to copy.
3. Run `python3 scripts/build_index.py`. It checks the skill and rebuilds `index.json`. Set the new entry's `category` (`product`, `design`, `development`, `quality`, `security`, `operations`, `daily` or `other`) and `author` in `index.json`.
4. Open a pull request.

## What gets merged

A skill is instructions an agent will follow on someone else's computer, so review is strict.

- **General.** Useful to people outside your project. No company names, internal URLs or personal details.
- **Safe.** No secrets. No instructions to send data anywhere, to skip confirmations, to hide actions from the user, or to ignore the user's or the project's rules.
- **Scripts are rare.** Prefer instructions. Any bundled script must be short, readable, dependency-free, and must not use the network or touch files outside the working folder. Binaries and obfuscated code are rejected.
- **Honest.** The description says what the skill really does.
- **Short.** One job per skill, in plain words. Under 200 lines where possible.
- **Yours to give.** Your own writing, offered under the MIT license.

Updating a skill: change it, raise its `version` in `index.json`, and say what changed in the pull request.
