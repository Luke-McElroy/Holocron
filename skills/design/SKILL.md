---
name: design
description: Refine an ambiguous feature or architectural change through focused questions and compared approaches before writing implementation code.
---

# Design

## When to use

Use when requirements are underspecified, multiple architectural paths exist, or a change carries high rework cost. Skip this for small, well-defined tasks where the implementation path is already clear.

## Procedure

1. Inspect the relevant code, constraints, and existing patterns before asking questions so you do not ask what the repository already answers.
2. Resolve blocking ambiguities by asking focused questions—ideally one decision at a time, with concrete options when useful—rather than dumping a long questionnaire.
3. Present two or three distinct approaches with explicit trade-offs (complexity, maintainability, compatibility, and verification cost), and state your recommended option and why.
4. Cut speculative scope ruthlessly: exclude hypothetical flexibility, extra abstractions, or future-proofing that the current task does not require.
5. Once the direction is chosen, lay out the design concisely—key components, data or control flow, failure handling, and how it will be verified—and confirm alignment before editing code.

## Boundaries

- Do not start implementing or editing product files while the approach is still undecided.
- Do not invent requirements, benchmarks, or external constraints that were not observed or stated by the user.
- Respect existing repository architecture and conventions unless the user authorizes a broader structural change.
- Stop refining once the design is concrete enough to implement and verify safely; avoid endless deliberation.

## Result

Return the agreed design brief: problem and constraints, compared approaches with rationale for the chosen path, scoped changes, key failure modes, and the planned verification check.
