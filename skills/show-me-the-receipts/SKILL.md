---
name: show-me-the-receipts
description: Plan and run proportionate checks that connect a change's intended behavior to inspectable evidence before reporting it complete.
---

# Show me the receipts

## When to use

Use before a meaningful change to decide how to prove it, and afterward to check the result. Small mechanical edits need a small check, not a verification project.

## Procedure

1. State the intended behavior, what must stay unchanged, and the important failure modes. Separate correctness requirements from performance budgets and subjective judgments.
2. Inspect the project's existing checks and required contribution rules. Choose the smallest set that covers the changed behavior and its risky boundaries. Prefer extending a relevant test over creating another test framework.
3. Establish the relevant baseline. For a bug, reproduce the failure when practical. Record pre-existing failures so they cannot be confused with regressions.
4. Make the behavior observable through a supported interface: a real user journey, command result, state transition, generated artifact, or side effect. Use unit, static, integration, and live checks for the distinct claims they can establish.
5. If decisive evidence is missing, propose the smallest test fixture or diagnostic capability needed. Get approval before adding dependencies, persistent instrumentation, or changing scope solely for verification.
6. Run the chosen checks against the settled change. Record commands, exit statuses, observations, and artifact locations. Inspect failures before attempting repairs; never weaken assertions to manufacture success.
7. Recheck affected claims after subsequent edits. Reuse evidence only while its source, inputs, configuration, and relevant environment remain valid.
8. For a check the current change adds or modifies, show that it fails on a known-bad input before you rely on a pass. Use a defective fixture or plant one defect in a throwaway copy under the environment-approved temp location. Keep passing evidence distinct from failing evidence. If demonstrating a failure is impractical, report that the check was never seen failing. Do not require mutation testing for every change or for unrelated existing checks.

## Boundaries

- Respect repository-required checks; proportionality does not waive them. Broaden beyond focused checks when risk, failures, or project policy requires it.
- A successful build, a worker's summary, or a screenshot alone does not prove unrelated runtime behavior. A static review cannot certify another operating system or a long-running workload.
- Preserve user changes. Use authorized accounts and isolated test state; do not send real messages, modify production data, or expose secrets as an incidental test.
- Clean up only resources the check created. Preserve useful evidence and describe anything left running.

## Result

Report what passed, failed, or remained blocked, with exact checks and evidence. Separate confirmed defects (location, trigger, and observed failure) from unconfirmed risks and coverage gaps. If the behavior was not exercised, say so instead of calling it verified.
