---
name: ducktective
description: Diagnose a bug or unexpected behavior from evidence before changing code, using a single testable hypothesis and a failing reproduction.
---

# Ducktective

## When to use

Use when investigating a bug, test failure, crash, or unexpected runtime behavior. Skip this for obvious typos or compiler errors whose cause is already established.

## Procedure

1. Before forming a theory, read the full failure output: stack traces, error codes, logs, and environment context.
2. Reproduce the failure on demand and note the exact trigger and conditions. Check recent changes, configuration, and dependencies if the behavior regressed. For an intermittent failure, repeat the reproduction and record failures out of total runs, for example 3 of 20.
3. Trace the failing path backward to its source. Compare against a working case or similar code to isolate what differs.
4. State one specific hypothesis ("the failure occurs because X") and run the smallest diagnostic check that can confirm or falsify it. Change one variable at a time; if the evidence contradicts the hypothesis, discard it and form a new one.
5. Once the root cause is confirmed, write or run a failing test that captures the defect when practical. Then implement the smallest fix that addresses the root cause.
6. Re-run the reproduction and relevant checks to confirm the fix and check for regressions. For an intermittent failure, use more runs than before the fix and compare the failure counts. Do not rerun until one pass occurs or call one passing run a fix. If sufficient repetition is impractical, mark the fix unconfirmed. Remove temporary diagnostic logging before finishing.

## Boundaries

- Do not apply speculative fixes before establishing the root cause.
- Stop and reassess the underlying assumption or architecture if three consecutive fix attempts fail; do not keep patching symptoms.
- Do not bundle unrelated cleanups or "nearby" fixes into a bug fix.
- Preserve existing user edits. Do not alter production state, run destructive commands, or weaken test assertions to make a failure disappear.

## Result

Report the reproduction, confirmed root cause with source locations, the minimal fix you applied, and the checks you ran. If the bug could not be reproduced or the root cause remains unconfirmed, state what was ruled out and the next diagnostic step.
