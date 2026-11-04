---
name: principle-prove-it-works
description: "Use after finishing a task and before you report it done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, a self-report, or 'it compiles.'"
---

# Prove it works

Verify every task output by checking the real thing directly. Do not infer from proxies, self-reports, or "it compiles."

**Why:** Unverified work has unknown correctness. Indirect checks feel cheaper than direct observation, such as file timestamps, output freshness, an agent's own report, or a cached screenshot. Acting on a wrong inference costs far more than checking the source.

Check the real thing, not a proxy:
- Check process liveness directly, not through derived state.
- Read the actual value, not a cached or derived copy.
- When a check fails, suspect the way you observed the system before you suspect the system.

## Script the check when you can

The strongest proof is a deterministic script that re-runs the same comparison. A one-time visual check is weaker. Write the script, run it, and keep its output as an artifact that a reviewer can re-run.

Keep the artifact visible to the reviewer. Commit it only for large or complex work whose trail must be auditable later, such as a big port or migration.
