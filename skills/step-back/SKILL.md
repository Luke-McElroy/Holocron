---
name: step-back
description: Reassess the goal and assumptions when failed fixes, workarounds, or parallel replacement paths keep accumulating.
---

# Step back

## When to use

Use when repeated fixes fail for the same reason, a small task keeps expanding, or the implementation now carries both a replacement and a growing compatibility path. Do not interrupt straightforward progress for a speculative redesign.

## Procedure

1. Pause new edits. Restate the actual outcome the user wants and the constraints that still apply.
2. List the attempted approaches, their evidence, and the assumption they share. Check whether failures contradict that assumption or merely reveal a local defect.
3. Compare continuing the present approach with one or two simpler alternatives, including removing unnecessary work. Account for migration, compatibility, user state, and verification cost.
4. Recommend a direction using what is known now. Say what evidence would change the recommendation. If more investigation is needed, propose a bounded next check rather than another speculative patch.
5. Get the user's decision before a material scope change, discarded work, dependency change, or redesign. If the current approach is supported, resume with a smaller next step and a clear check.

## Boundaries

- Do not reset, delete, or overwrite work to demonstrate a cleaner direction. Preserve user changes and explain what could be reused.
- A fresh design is not inherently better than an incremental fix. Compare actual costs and risks.
- Distinguish observations from hypotheses. Do not turn a plausible root cause into a fact without evidence.
- This skill does not authorize autonomous retries, a rewrite, or publishing changes.

## Result

Give a concise decision brief: current problem, evidence, alternatives, recommendation, and the next check or decision required. Stop reassessing once a direction is agreed and its next step is clear.
