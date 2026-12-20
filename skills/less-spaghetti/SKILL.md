---
name: less-spaghetti
description: Reduce complexity in understood, working code while preserving behavior and keeping the change scoped.
---

# Less spaghetti

## When to use

Use after a feature works, during a readability review, or when duplication and indirection make maintenance harder. Do not simplify code you have not understood or code about to be replaced.

## Procedure

1. Read the target, its callers, relevant tests, and local conventions. Identify observable outputs, errors, side effects, ordering, public interfaces, and performance constraints.
2. Name the specific difficulty a reader faces. Prefer removing dead paths, duplicate decisions, misleading names, or abstractions that add no useful boundary over introducing new machinery.
3. Choose a small change with an explainable equivalence. Keep meaningful names and abstractions that support domain reasoning, testability, or compatibility.
4. Change one coherent piece at a time. Run the relevant checks and inspect the diff. Retain the change only if behavior is preserved and the code is easier to follow.
5. Check that the final result fits neighboring code and that no unrelated refactors slipped in. Stop when the stated readability problem is resolved.

## Boundaries

- Preserve behavior, including errors, ordering, mutation, and externally visible timing contracts. A shorter expression is not automatically equivalent.
- Do not rewrite tests to accept changed behavior. If the desired change is functional, identify it separately and confirm scope.
- Do not trade measured performance or a necessary compatibility boundary for aesthetics. Measure where the proposal could materially affect a known budget.
- Preserve existing user edits and stay within the requested files or behavior. Do not install tooling or publish changes without authorization.

## Result

Explain which complexity was removed, why behavior should be equivalent, and what checks support that conclusion. Include remaining uncertainty. Fewer lines alone is not a successful result.
