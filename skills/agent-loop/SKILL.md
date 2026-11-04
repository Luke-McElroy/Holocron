---
name: agent-loop
description: "Set up a loop that re-runs an agent on the same task until a check passes or a limit is reached, using whatever loop support the current tool has, or building one when it has none. Use when another skill (such as ralph-loop) needs a loop, or when the user asks for repeated autonomous iteration."
---

# Agent loop

A loop runs the agent again after each turn, on the same task, until a stop condition holds. Other skills, such as ralph-loop, define what to check. This skill covers how to make the loop run in the tool you are using.

## Requirements

Every loop needs these three parts, whatever tool runs it:

1. **State.** A file that holds the task prompt, the iteration count, the iteration limit, and the stop condition.
2. **Check.** After each turn, decide whether to stop. Stop when the stop condition holds or the limit is reached. Otherwise continue.
3. **Driver.** The mechanism that runs the check and sends the prompt into the same session again. The driver depends on the tool.

Keep the same session across iterations. A fresh session loses the agent's earlier work, and the loop stops making progress.

## Choose a driver

Try these in order. Use the first one that works.

1. **Built-in loop or hook.** Check the tool's docs or `--help` for a loop, repeat, or goal feature. Also check for a turn-end hook that can send a follow-up message. If one exists, use it. Confirm the exact event name and the way to send a follow-up before you build on it.

2. **Outer script.** If the tool has no loop feature, write a short script. The script runs the agent's command-line tool once per iteration, resumes the same session each time, and passes the prompt. It runs the check between iterations and stops when the check passes or the limit is reached. Find the tool's resume flag first, such as a continue or resume option, and confirm it keeps the session. Put the script in the project, make it executable, and name its command in the state file.

3. **Self-driven.** If the tool cannot re-send a prompt at all, the agent runs the check at the end of each pass itself, increments the iteration count itself, and keeps working in the same turn. Tell the user this loop stops when the agent stops. It has no outside driver to restart it.

## Rules for any driver

- Set a maximum number of iterations. Use a finite number unless the user asks for unlimited runs.
- Report the driver you chose, and why, before you start.
- Remove the state file when the loop ends, whether it finished or hit the limit.
