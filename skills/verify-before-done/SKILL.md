---
name: verify-before-done
description: "Prove that work is complete before saying so. Use before reporting a task finished, a bug fixed, tests passing, or a change ready to merge."
---

# Verify before done

"Done" is a claim. Make it only with evidence from this session.

## The rule
Before saying something works, run the thing that shows it works, read the output, and only then say so.

| Claim | Evidence needed |
|---|---|
| Tests pass | The test command's output, this session, zero failures |
| It builds | The build command exiting successfully |
| The bug is fixed | The reproduction no longer fails |
| The UI is right | Having looked at it rendered |
| Requirements met | Each one checked against the result, line by line |

## How
1. Name the command or check that proves the claim.
2. Run it fresh. An earlier run doesn't count after further changes.
3. Read the whole result, including warnings and the exit code.
4. Report what was run and what it showed.

## Honest reporting
- If something could not be verified, say what and why. "Not tested" is useful; a guess dressed as a result is not.
- If a check fails, say so with the output. Don't soften it.
- If a step was skipped, say that.
- Avoid "should work", "probably fixed", "looks good": either it was checked or it wasn't.
