---
name: docs-without-slop
description: Draft or revise technical documents for a specific reader and task while preserving factual meaning, code, and necessary uncertainty.
---

# Docs without slop

## When to use

Use for READMEs, explanations, procedures, reference material, proposals, and review descriptions. For small copy edits, make the edit directly rather than creating a documentation project.

## Procedure

1. Identify the reader, their task, and the document's purpose. Infer these from context when clear. Ask only when the answer would materially change the document.
2. Choose a useful structure: a tutorial with visible progress, steps toward a goal, reference organized for lookup, or an explanation of decisions and relationships. Split distinct purposes when the reader would otherwise struggle to navigate.
3. Check claims against available sources. Use exact symbols, paths, commands, and product terms. Say when information is inferred, version-dependent, unavailable, or not tested.
4. Draft the smallest complete account. Put the main point first. Introduce unfamiliar terms, name the actor where helpful, and put warnings and prerequisites before the steps they affect.
5. Edit for reader effort. Remove filler, repetitive openings, vague praise, forced metaphors, and obvious AI-writing patterns (inflated framing, superficial `-ing` commentary, vague attributions, rule-of-three padding) that add no fact or instruction. Split dense sentences without turning prose into fragments.
6. Verify links, examples, counts, and commands as far as the task permits. Do not run an example that changes external state merely to validate the prose. Record any untested examples.
7. Re-read for meaning and tone. Preserve project conventions and the user's voice; do not impose a punctuation or vocabulary ban that makes the content less accurate.

## Boundaries

- Preserve quotations, literal identifiers, code semantics, and necessary uncertainty. Do not replace technical terms just because they sound formal.
- Do not invent measurements, citations, outcomes, or assurances. A clean sentence is not a reason to remove a real caveat.
- Follow the target language and repository formatting for examples. Keep code and prose rules distinct.
- Stay within the authorized document scope. Do not modify product behavior, expose private material, commit, or publish without authorization.

## Result

Return the requested document or edit, not a report about the writing process. Mention material factual gaps or untested instructions when they affect use. Keep a change summary separate when the user needs one.
