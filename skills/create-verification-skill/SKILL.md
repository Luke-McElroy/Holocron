---
name: create-verification-skill
description: "Generate a project-local verification skill that drives your app the way a user does, in any language, framework, or platform. Use for \"make a control skill for this repo\", or when a project has no scripted way to prove UI, CLI, or service behavior."
---

# Create a verification skill

Every serious project needs a scripted way to drive the real app and prove behavior: launch it, exercise a feature as a user would, and capture evidence. This skill generates that as a project-local skill named `verify-<app>/`, placed in the project's skills folder (see below). The output is for the next agent. That agent reads it cold, mid-task, and has never seen the app.

## 1. Interview the repo

Answer from the codebase. Ask the user only what you cannot observe.

- **Surface:** the primary user-facing surface (web UI, CLI or TUI, desktop, API, mobile, or library). Note the others.
- **Run:** the repo's documented dev command, from package scripts, a Makefile, or the README quickstart. Note ports, env vars, seed data, and auth.
- **Drive:** existing harnesses first (Playwright or Cypress specs, expect scripts, PTY helpers, curl-able endpoints, debug ports). Otherwise use a generic recipe: browser over CDP for web and Electron, tmux or a PTY for CLI and TUI, plain HTTP for services.
- **Observe:** screenshots, terminal transcripts, response bodies, logs, exit codes, DB state.
- **Isolate:** can two instances run side by side (ports, data dirs, profiles)? If not, say so in the generated skill. Refusing to double-drive a shared instance beats corrupting the user's session.

If the checkout does not build or start, fix that first or report it precisely. A skill written against a broken base teaches wrong steps. If an irrelevant missing asset blocks startup, such as a static dir the API never serves or a sample config, the generated skill may create it. Mark it as verification scaffolding and remove it in cleanup.

## 2. Generate the skill

Write `<skills-folder>/verify-<app>/SKILL.md`. The skills folder is the one your agent tool reads project skills from, such as `.cursor/skills/`, `.claude/skills/`, `.opencode/skills/`, or `.agents/skills/`. If you cannot tell which one applies, ask the user. The frontmatter needs `name: verify-<app>` and a `description` that names the app, the surface, and when to use it. Without frontmatter the skill never registers.

Ground every section in what the interview found. Leave no placeholders.

- **Launch:** the exact start command, and how to tell it is ready (a log line, a prompt). Launch must reach a usable state from an empty data dir, including migrations and seed data. Ready means usable, not just a process that answers. A database health check can pass while init scripts still run. Include teardown. A short-lived CLI or TUI has no server to keep alive. For those, launch means building the binary or installing deps once, then starting each drive in its own isolated PTY or tmux session.
- **Doctor:** one read-only check that answers "is this instance worth driving?" It confirms the process is up, the build or version is right, the port is ours, and auth is valid. Agents run it first whenever anything looks off.
- **Drive:** the harness recipe with real selectors and commands from this repo, not examples. Prefer stable handles (ARIA labels, data attributes, prompt strings, route paths) over coordinates and tab order.
- **Evidence:** what to capture for a proof, and where it goes. The proof standards:
  - Exercise the real user path. No internal setters or test-only endpoints.
  - Capture the action and the resulting state, not just the final screen.
  - Verify side effects (files written, rows inserted, messages sent) alongside what is visible.
  - Mock only where a production boundary already isolates the external system.
  - For a dry run or test mode, verify what it skips by observing files, network, and git refs. Do not trust the name. Some dry runs still touch the network or open a browser.
- **Cleanup:** tear down only what the run created. Never kill by process name. Kill what you started. Cleanup removes instances and scratch state, never evidence. Proof artifacts survive teardown, in a location the skill names.
- **Helpers:** shipped scripts are executable, and their invocation appears in the skill body. A helper the reader must reverse-engineer is not a helper.

## 3. Seed the feature map

Create `<skills-folder>/verify-<app>/features/README.md` and one file per user-facing feature. Start with the top 3 to 5, found in routes, commands, menus, or docs. Follow the shape of [`references/feature-map-example/`](references/feature-map-example/): a README index and one file per feature.

Each feature file answers, from the user's view: what the feature is, how to reach it, how to drive it with the harness, and what observable end state proves it works. Use four H2 headings: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, and `Gotchas`.

If seed data lacks a precondition a journey needs, the journey reports a failure. Record the reason in that feature's `Gotchas`. Never weaken a journey to make it pass. The map is the repo's maintained verification source. A proof that drives one convenient entry point is incomplete when the map lists others.

## 4. Prove the generated skill

Run the generated skill end to end once: launch, run doctor, drive one mapped feature, capture evidence, and clean up. One feature is enough, because the map lets later runs cover the rest. After cleanup, confirm the evidence still exists at the named location. A cleanup that deletes the proof fails this step. Fix what fails. Run the generated cleanup after every failed iteration too, so broken attempts do not strand processes or ports.

A skill that was never executed is a draft, not a deliverable. If you proved it in a stand-in for the real target, such as a container in place of a fresh VM or a local stack in place of a remote one, list every setup step the stand-in did that the target will not. Those steps stay unverified until a run on the real target covers them.

## 5. Offer the maintenance loop

Point the user to the maintain-verification-skill skill for keeping the map current as the app changes. Suggest a cadence only if they ask.
