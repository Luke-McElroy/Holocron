<p align="center">
  <img src="assets/holocron-landscape.png" alt="A glowing blue holocron on a stone plinth in a dark, ancient hall, with a holographic network of data panels rising above it and a small robot drone nearby" width="100%">
</p>

<h1 align="center">
  <img src="assets/icon.png" alt="Holocron icon: a glowing blue crystal cube with metal bands" width="72" align="absmiddle">
  Holocron
</h1>

<p align="center"><strong>The few agent skills worth keeping.</strong><br>Short, plain, written by hand, and built to run in any agent harness.</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-4fc3ff.svg"></a>
  <a href="#skills"><img alt="Skills: 10" src="https://img.shields.io/badge/skills-10-ffb84d.svg"></a>
  <a href="#use-it-in-any-harness"><img alt="Harness: any" src="https://img.shields.io/badge/harness-any-9fdcff.svg"></a>
  <a href="#why-holocron"><img alt="Written by hand" src="https://img.shields.io/badge/written%20by-hand-3ddc84.svg"></a>
  <a href="https://github.com/Luke-McElroy/Holocron/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/Luke-McElroy/Holocron.svg"></a>
  <a href="#status"><img alt="Status: early" src="https://img.shields.io/badge/status-early-lightgrey.svg"></a>
</p>

Holocron is a small, curated set of skills for coding agents. Each skill does one job well and names the situation where it helps. The skills are written to run in any harness that reads skill folders. The list changes slowly. Skills get cut as often as they get added.

<p align="center">
  <img src="assets/thumbnail.png" alt="A glowing blue holocron projecting a network of light above a stone plinth" width="480">
</p>

## Quick start

1. Pick a skill from the list below.
2. Copy its folder, such as `skills/unslop/`, into the skills folder your agent reads.
3. Ask for it by name, or describe the situation. The agent loads the skill when the description matches.

Restart the agent if it does not pick up a new skill.

## Skills

| Skill | Use it when |
| --- | --- |
| [unslop](#unslop) | You need to remove AI writing patterns from a draft before people read it. |
| [create-verification-skill](#create-verification-skill) | A project has no scripted way to prove that its app works. |
| [maintain-verification-skill](#maintain-verification-skill) | The app changed, and the verification skill may no longer match it. |
| [principle-prove-it-works](#principle-prove-it-works) | You are about to tell someone a task is done. |
| [swarm](#swarm) | One job splits into many slices, or several approaches need a race. |
| [agent-loop](#agent-loop) | A task needs the agent to repeat itself until a check passes. |
| [ralph-loop](#ralph-loop) | You want a Ralph loop with a state file, a completion promise, and a limit. |
| [how](#how) | You need to understand a subsystem before you change it. |
| [why](#why) | You need the reason some code exists before you remove or change it. |
| [bro](#bro) | The last answer was too technical. |

### unslop

Removes AI writing patterns from any text: AI vocabulary, em dashes, chatbot phrases, filler, and dense sentences. It has 28 numbered rules, each with examples.

- **Use it when:** a draft, doc, PR description, or post is about to go to a reader.
- **Example prompt:** "Unslop this PR description."
- **Needs:** nothing. It works on any text.

### create-verification-skill

Generates a project-specific skill that launches your app, drives it the way a user would, and captures evidence. The generated skill has five steps: launch, doctor (a read-only health check), drive, evidence, and cleanup. It also builds a feature map with one file per user-facing feature. The generator runs the new skill once before it hands off.

- **Use it when:** a repo has no scripted way to prove that its UI, CLI, or service behaves correctly.
- **Example prompt:** "Create a verification skill for this repo."
- **Needs:** a way to run the app locally and a way to drive it, such as a browser automation tool or a shell.

### maintain-verification-skill

Keeps a project's verification skill and feature map accurate. It reads the source for each feature, drives every feature live, sorts each problem as doc drift, a harness gap, or a product bug, and opens at most one pull request with proven fixes. Each run ends as `clean`, `changed`, or `blocked`.

- **Use it when:** merges or weeks of changes may have made the feature map stale.
- **Example prompt:** "Audit the verification skill against the last 30 commits."
- **Needs:** read access to the source and a way to drive the app.

### principle-prove-it-works

Checks the real output before you report a task done. It favors the actual artifact over a proxy, such as "it compiles," a file timestamp, or an agent's own summary. It also asks for a deterministic script when one can rerun the check.

- **Use it when:** you finish any task that changes behavior.
- **Example prompt:** "Prove it works before you say it is done."
- **Needs:** nothing extra.

### swarm

Fans out N parallel workers, each on its own slice or race arm, then returns one report. The orchestrator plans the slices, dispatches the workers, and checks each result. It drops results that lack the commit SHAs or method its brief names, and it records gaps instead of counting them as passes.

- **Use it when:** coverage across many files or routes is needed, you want to race two approaches, or you want to explore an unknown area in parallel.
- **Example prompt:** "Swarm this. Check all 40 API routes for missing auth."
- **Needs:** sub-agents or background workers. Without them, the swarm runs one worker at a time and says so in the report.

### agent-loop

Runs the same task again after each turn until a check passes or a limit is reached. It works out how the current tool can loop. It uses the tool's own loop or turn-end hook when one exists. When none exists, it writes a short script that resumes the same session on each pass. As a last resort, the agent checks itself and keeps going within one turn.

- **Use it when:** another skill needs a loop, or the user asks for repeated autonomous work.
- **Example prompt:** "Loop on this migration until the test suite passes, with a limit of 15 passes."
- **Needs:** a way to resume the same session. Without one, the loop starts cold on each pass, so the skill warns about it.

### ralph-loop

Defines a Ralph loop. It writes a state file with the task prompt, an iteration counter, a limit, and an optional completion promise. It then sends the same prompt back after each turn until the agent outputs the promise or the limit is reached. The skill uses agent-loop to run the loop.

- **Use it when:** you want iterative, self-referential work with a clear finish line.
- **Example prompt:** "Start a Ralph loop on the todo API, max 20 iterations, promise COMPLETE."
- **Needs:** the same as agent-loop.

### how

Explains how a subsystem works, the way a senior engineer would explain it to someone who is joining the team. It produces an overview, key concepts, the flow step by step, where things live, and gotchas. Large subsystems get parallel explorers and one explainer. Small questions get one pass.

- **Use it when:** you need to understand code before you change it, or you need to know where something should live.
- **Example prompt:** "How does the sync queue retry failed jobs?"
- **Needs:** read access to the code. Sub-agents speed up large subsystems but are not required.

### why

Finds the reasons behind code by searching its history: commits, pull requests, tickets, docs, chat, and error data. Each claim is graded as direct, supported, inferred, speculative, or unknown, and each one cites its source. Gaps appear in the answer rather than being filled with guesses.

- **Use it when:** you want to know why code is shaped the way it is before you remove, rename, or rewrite it.
- **Example prompt:** "Why do we retry this call three times?"
- **Needs:** git and the GitHub CLI for history. Issue trackers, docs, and chat need their MCP servers. Without them, the answer lists those sources as gaps.

### bro

Restates your last message in plain language, with no jargon. It is one short instruction, and nothing else.

- **Use it when:** the last answer used terms you do not want to parse.
- **Example prompt:** "bro"
- **Needs:** nothing.

## Use it in any harness

Each skill is a folder with a `SKILL.md` file. The file starts with a short header that gives the skill's name and says when to use it. The rest is plain instructions.

The skills describe what the agent needs to do, not which tool names to call. A skill says "spawn a worker" or "run a loop," then explains how to do that with whatever the harness offers. When a feature is missing, the skill says what to do instead. For example, the swarm runs one worker at a time.

Copy a skill into the skills folder your harness reads. Common folders include `.claude/skills/`, `.cursor/skills/`, and `.opencode/skills/`. Check your harness's docs if you use a different one.

## Why Holocron

Most skill collections are long. Many skills read like generic advice, and agents follow that advice without adding much. Holocron takes a narrower path.

- **Few skills.** A skill stays only if it changes how work gets done.
- **Plain writing.** Each skill passes the unslop rules before it lands.
- **Concrete instructions.** Numbers, mechanisms, and named tools beat general advice.
- **Short files.** Anything a reader would skip gets cut.
- **Any harness.** Skills name what the agent needs to do. They do not depend on one vendor's tool names.

## Writing a skill

Every skill in this repo follows four rules.

1. Open with what the skill does and when to use it.
2. Run the unslop pass on the finished text. The rules live in [skills/unslop/SKILL.md](skills/unslop/SKILL.md).
3. Keep the skill short. Cut any part a reader would skip.
4. Create the skill as `skills/<skill-name>/SKILL.md`.

## Repository layout

```
skills/
  <skill-name>/
    SKILL.md             The skill itself
assets/                  Images used in this README
LICENSE                  MIT license for Holocron
NOTICE                   Copyright notices for the projects that Holocron builds on
```

Every skill sits directly under `skills/`. There are no category folders.

Git tracks only the skills, this README, the license files, the README assets, and the `.gitignore` file. Everything else stays local.

## Credits

Holocron builds on two public projects. Both are MIT licensed. The full notices are in [NOTICE](NOTICE).

- [P-Stack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan. The unslop, create-verification-skill, maintain-verification-skill, principle-prove-it-works, swarm, how, why, and bro skills come from P-Stack. Some are shorter or adapted. The unslop skill, the `how` templates, and the `why` templates have changed from P-Stack's text. The `why` templates and the create-verification feature-map example are copied as-is.
- [Ralph Loop](https://github.com/cursor/plugins/tree/main/ralph-loop) by Cursor. The ralph-loop skill comes from it, and agent-loop builds on its design.

Matt Pocock's skills shaped how this repo is organized. No code or text from them is in this repo.

## Status

Early. Ten skills so far. Skills get cut as often as they get added.

## License

Holocron is released under the [MIT License](LICENSE). Copyright notices for the material taken from P-Stack and Ralph Loop are in [NOTICE](NOTICE).
