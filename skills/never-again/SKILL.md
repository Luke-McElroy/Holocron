---
name: never-again
description: Turn a resolved recurring problem or costly non-obvious failure into the smallest durable improvement, or recommend no change.
---

# Never again

## When to use

Use after repeated workflow friction or a resolved bug whose cause is likely to be rediscovered. Do not generate reusable assets merely because a task ended.

## Procedure

1. Identify the concrete failure or repeated effort using the current task and authorized records. Name which defense failed: scope control, source-of-truth check, verification depth, review, or missing guardrail. Do not stop at the immediate symptom. Separate what actually happened from what might become useful later.
2. Inspect existing tests, code structure, guidance, tools, and skills that already address it. Prefer extending one clear owner over adding another overlapping rule.
3. Choose the smallest durable intervention. Prefer making the bad state impossible or detectable in code or a regression check. Use a nearby comment for a surprising constraint, a short repository instruction for recurring decisions, or a skill for a stable multi-step workflow.
4. State the expected benefit, supporting evidence, scope, and maintenance owner. If the evidence is weak, the issue is temporary, or an existing asset already covers it, recommend no change.
5. Apply only authorized changes. Keep lasting guidance concise: the condition, why it matters, and a pointer to authoritative code or tests. Remove stale advice when replacing it.
6. Check the improvement. Run a regression check, exercise the procedure, or review the guidance against a concrete example. Record what is established and what still needs a future trial.

## Boundaries

- Do not collect private session history, messages, credentials, or unrelated logs by default. Ask before using records outside the authorized task.
- Preserve lessons rather than transcripts. Do not store sensitive examples or temporary status as permanent instructions.
- Do not create agents, change global configuration, grant access, or install skills without approval. A recommendation is not permission to apply it.
- Do not add generic advice the agent already receives or a detailed procedure to every session's instructions. Keep rarely used detail on demand.

## Result

Report the observed problem, chosen intervention, evidence, and remaining validation. If nothing earns a durable change, say so. A smaller collection is a valid outcome.
