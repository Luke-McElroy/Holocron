---
name: you-shall-not-merge
description: Assemble a concise pre-landing review pack with current verification evidence and require explicit action-specific approval before committing, pushing, or merging.
---

# You shall not merge

## When to use

Use before committing, pushing, opening or updating a pull request, merging, or applying a broad generated patch when the user has not already explicitly approved that exact action. Read-only inspection and local planning do not require this gate.

## Procedure

1. Inspect the current diff, changed files, and repository state (`HEAD` commit, branch, and working tree) rather than relying on earlier summaries. Check the agent's own changes against the task intent. Look for formatting-only edits, nearby-code edits, leftover debugging code, and symbols the change made unused. Remove or separate only the agent's own unrelated changes and preserve user work. Report pre-existing dead code instead of deleting it. Do not require per-hunk justification for changes that plainly serve the task.
2. Check whether verification evidence is fresh for the current diff. If files changed after the last check, re-run the relevant checks or mark verification stale.
3. Identify sensitive areas the change touches: authentication, authorization, secrets, payments, permissions, shell or code execution, data migrations, hooks, or repository configuration.
4. Assemble a compact review pack with intent, diff summary, files changed, severity-ranked risks, commands run and observed results, missing checks or coverage gaps, open questions, and the exact action awaiting approval. For each risk, record its location, supporting evidence, and smallest known fix. Label a risk without evidence "unverified".
5. Set the gate state: `needs_fixes` if blocking risks or stale or missing verification exist, or `awaiting_human` when the change is ready for a decision. Pause before executing the landing action.
6. Execute only the specific action the user approves. If requested fixes modify the diff after approval, refresh verification and update the review pack before landing.

## Boundaries

- Never self-approve. Green tests, a passing continuous integration run, or an automated review pass are evidence for the pack, not human authorization.
- Approval is action-specific. Permission to commit does not authorize pushing, opening a pull request, merging, or deleting branches.
- Do not hide unverified paths, skipped checks, or unrelated working-tree changes from the review pack.
- Preserve unrelated user edits; do not stage, revert, or discard files outside the approved scope.

## Result

Return the review pack with exact file paths, current revision, verification evidence, risks, and gate state (`needs_fixes` or `awaiting_human`), naming the single action that requires confirmation.
