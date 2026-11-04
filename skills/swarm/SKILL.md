---
name: swarm
description: "Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration."
disable-model-invocation: true
---

# Swarm

Run N independent workers in parallel and return one report. The orchestrator plans, dispatches, and aggregates. Workers do the work. Do not run worker slices in the orchestrator's own context. That defeats the purpose.

## What the tool must provide

Use whatever your tool offers for this. Names differ by tool.

- **Spawn:** start a worker with its own context from a self-contained brief. Sub-agents, a Task tool, or background tasks all qualify.
- **Parallel:** run several workers at once. Background dispatch with a status check is ideal.
- **Result:** read each worker's final report when it finishes.
- **Isolation:** give writing workers a separate worktree or output directory. Use a cloud sandbox when the tool offers one.

If the tool cannot run workers in parallel, run them one at a time, each in a fresh context. Note in the report that the swarm ran serially.

## Start

Open a todo list with one entry per phase before you spawn anything: Frame, Fan out, Aggregate, and Report.

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm returns.
2. Choose the shape: partition into slices, race N workers on identical briefs, or mix both. For a race or a mixed shape, declare `first pass`, `rank all`, or `best-of` before you spawn.
3. Choose the worker model. If your setup names a worker model in a config file, use it. Otherwise the workers inherit the parent model. For a model race, name each arm's model up front. Match each worker's reasoning effort and speed to its job.
4. For writing workers, assign each one its own output location. When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method: the sample count, what one sample is, and the order. Workers record both in their results.

## Phase B: Fan out

Spawn all N workers in one batch. Run them in the background if your tool supports it, so the orchestrator stays free.

Every brief stands alone. It includes the goal, the scope, the exact slice or race arm, how to verify, and the report format. Reports use `PASS`, `ISSUES`, or `BLOCKED`, with evidence. A worker that can prove a defect reports `ISSUES` and lists every provable issue, not only the first.

If a worker drops out, continue with N-1 and note it.

## Phase C: Aggregate

Read the terminal results. Drop a result that does not record the SHAs and method its brief names. Respawn that worker once. After a second miss, record a gap. A gap does not count as a pass. Coverage needs a result for every required slice. For a race, apply the rule declared up front: first pass, rank all, or best-of. Do not paste raw worker output.

## Phase D: Report

Return one consolidated report. Include the table, one-line issue summaries, gaps and dropouts, the race rule when one applies, and whether the swarm ran in parallel or serially.
