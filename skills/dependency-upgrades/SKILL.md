---
name: dependency-upgrades
description: "Add, upgrade or audit third-party dependencies safely. Use when bumping versions, responding to a security advisory, choosing a library, or cleaning up what a project depends on."
---

# Dependency upgrades

Every dependency is code you run and must keep up with. Add few, keep them current.

## Choosing one
- Is it needed? A few lines of your own may beat a package.
- Is it maintained (recent releases, issues answered), widely used, and licensed compatibly?
- What does it pull in? Check its own dependencies and size.
- Verify the exact name and publisher: lookalike package names are a common attack.

## Upgrading
1. Read the changelog and migration notes between your version and the target. Look for breaking changes and deprecations.
2. One dependency (or one related group) at a time, on its own branch.
3. Patch and minor updates routinely; major versions deliberately, one major at a time.
4. Update the lockfile with the package manager, never by hand. Commit it.
5. Build, run the full tests, and exercise the features that use it.
6. If it breaks, fix the code to the new API; don't pin back and forget.

## Security advisories
- Check whether the vulnerable code path is actually used, but prefer upgrading over arguing.
- If no fix exists: mitigate, replace, or record the accepted risk with a date to revisit.
- Run the ecosystem's audit tool in CI.

## Hygiene
- Pin exact versions through a lockfile so builds are repeatable.
- Remove dependencies nothing uses.
- Keep upgrades small and frequent: a year of drift is a project of its own.
- Be wary of install scripts and of packages published minutes ago.

## Report
What moved from which version to which, what the notes said that mattered, what was changed in the code, and what was run to verify.
