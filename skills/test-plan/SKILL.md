---
name: test-plan
description: "Plan what to test for a feature or change, derived from its requirements and risks. Use before testing a feature, when writing test cases from acceptance criteria, or when deciding how much testing is enough."
---

# Test plan

Testing everything is impossible. A plan says what will be tested, how, and what won't be.

## 1. Understand what was promised
Read the spec, the design and the change itself. List every acceptance criterion and every state the UI can be in. Ask about anything untestable or ambiguous now, not at the end.

## 2. Find the risk
Where would a failure hurt most or be most likely?
- Money, data loss, security, privacy.
- New or heavily changed code; complicated logic; integrations with other systems.
- What broke before.
Spend effort in proportion.

## 3. Derive cases
For each criterion, at least one case that passes and the cases that should fail. Then widen systematically:
- **Boundaries**: zero, one, many, the maximum, one beyond it.
- **Input classes**: valid, invalid, empty, very long, special characters, other languages.
- **States**: first use, existing data, mid-flow interruption, repeat, back button, refresh.
- **Roles and permissions**: each role, and no access.
- **Failure**: network loss, slow responses, a dependency down, concurrent edits.
- **Compatibility**: browsers, devices, screen sizes, as the product requires.
- **Regression**: what nearby behaviour could this change have disturbed?

## 4. Write cases someone else could run
Id, what it verifies (link to the criterion), preconditions and data, steps, expected result. One thing per case.

## 5. Choose the level
Automate what is stable, repeatable and valuable to run on every change; cover logic in unit tests, contracts in integration tests, and only the critical journeys end to end. Explore by hand what is new, visual or hard to predict.

## 6. Report
Per case: pass, fail, blocked, with actual results and evidence. Then the verdict: ready, ready with known issues, or not ready, and what was not tested.
