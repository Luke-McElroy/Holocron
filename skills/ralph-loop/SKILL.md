---
name: ralph-loop
description: Start a Ralph Loop for iterative self-referential development. Use when the user asks to run a ralph loop, start an iterative loop, or wants repeated autonomous iteration on a task until completion.
---

# Ralph loop

## Trigger

The user wants a Ralph loop: an iterative loop that feeds the same prompt back after every turn, so the agent sees its own previous work on each iteration.

## The contract

A Ralph loop has three parts. This skill defines the first two. Your tool supplies the third.

1. **State.** A file at `.ralph/scratchpad.md` holds the loop settings and the task prompt.
2. **Check.** After each turn, decide whether the loop stops or continues.
3. **Driver.** Something that runs after each turn, performs the check, and re-sends the prompt into the same session when the loop continues. The driver is tool-specific. See [Drivers](#drivers).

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

### Drivers

Pick the driver that matches your tool. If none fits, use the fallback.

- **Cursor:** the reference plugin at `reference/cursor-plugins/ralph-loop/` uses a stop hook for the check and continue steps, and an after-response hook for the promise match. Copy its approach, not its paths.
- **Claude Code and other tools:** use a turn-end hook, if the tool has one that can send a follow-up message. Check the tool's docs first.
- **OpenCode:** plugins can send a prompt into a session, but the docs do not yet name a turn-end event. Confirm one before you build a plugin driver. Until then, use an outer script that resumes the same session once per iteration. Confirm the CLI's resume flag first. A fresh session loses the agent's previous work, which breaks the loop.
- **Fallback, no driver:** the agent runs the check itself at the end of each pass, increments `iteration` itself, and keeps working in the same turn. This works, but nothing re-prompts the agent between turns, so it stops early when the agent stops.

## Guardrails

- Output `<promise>TEXT</promise>` only when the statement is completely and genuinely true.
- Never output a false promise to escape the loop.
- Always set `max_iterations` as a safety net.

## Output

Confirm the loop is active. State the prompt, the iteration limit, and the promise if one is set. Then start the task immediately.
