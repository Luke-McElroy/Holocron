---
name: ralph-loop
description: Start a Ralph Loop for iterative self-referential development. Use when the user asks to run a ralph loop, start an iterative loop, or wants repeated autonomous iteration on a task until completion.
---

# Ralph loop

## Trigger

The user wants a Ralph loop: an iterative loop that feeds the same prompt back after every turn, so the agent sees its own previous work on each iteration.

## The contract

A Ralph loop has three parts. This skill defines the state and the check. The agent-loop skill explains how to run the loop in the current tool.

1. **State.** A file at `.ralph/scratchpad.md` holds the loop settings and the task prompt.
2. **Check.** After each turn, decide whether the loop stops or continues.
3. **Driver.** The mechanism that re-sends the prompt. Follow the agent-loop skill to choose one for the current tool.

### Set up the state

Gather the task prompt and two optional settings:

- `max_iterations`: a number. The default `0` means unlimited.
- `completion_promise`: text, or `null` if unset.

Create `.ralph/` if it does not exist. Write `.ralph/scratchpad.md` in this exact format:

```markdown
---
iteration: 1
max_iterations: <N or 0>
completion_promise: "<TEXT>" or null
---

<the user's task prompt goes here>
```

Example:

```markdown
---
iteration: 1
max_iterations: 20
completion_promise: "COMPLETE"
---

Build a REST API for todos with CRUD operations, input validation, and tests.
```

Quote `completion_promise` in the frontmatter if it contains special characters.

### Check after each turn

Stop the loop when either condition holds. Remove the state file when you stop.

- The turn's output contains `<promise>TEXT</promise>`, and TEXT matches `completion_promise` after trimming and collapsing whitespace.
- `max_iterations` is greater than 0, and `iteration` has reached it.

Otherwise, continue. Increment `iteration` by one, then send the prompt again with this header:

```text
[Ralph loop iteration N.]
```

If a completion promise is set, the header also tells the agent how to finish: output `<promise>TEXT</promise>` only when the statement is genuinely true.

## Guardrails

- Output `<promise>TEXT</promise>` only when the statement is completely and genuinely true.
- Never output a false promise to escape the loop.
- Always set `max_iterations` as a safety net.

## Output

Confirm the loop is active. State the prompt, the iteration limit, the promise if one is set, and the driver you chose. Then start the task immediately.
