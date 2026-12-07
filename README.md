<p align="center">
  <img src="assets/holocron-landscape.png" alt="A blue holocron projecting illuminated records" width="100%">
</p>

<h1 align="center">
  <img src="assets/icon.png" alt="Holocron icon: a glowing blue crystal cube with metal bands" width="64" align="absmiddle">
  Holocron
</h1>

<p align="center">
  <strong>Seven agent skills worth keeping.</strong><br>
  Short, plain, written by hand, and portable across Claude Code, Codex, and OpenCode.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-4fc3ff.svg"></a>
  <a href="#skills"><img alt="Skills: 7" src="https://img.shields.io/badge/skills-7-ffb84d.svg"></a>
  <a href="#run-it-in-any-harness"><img alt="Harness: any" src="https://img.shields.io/badge/harness-any-9fdcff.svg"></a>
  <a href="#why-holocron"><img alt="Written by hand" src="https://img.shields.io/badge/written%20by-hand-3ddc84.svg"></a>
  <a href="https://github.com/Luke-McElroy/Holocron/actions/workflows/check.yml"><img alt="Check skills" src="https://github.com/Luke-McElroy/Holocron/actions/workflows/check.yml/badge.svg"></a>
  <a href="https://github.com/Luke-McElroy/Holocron/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/Luke-McElroy/Holocron.svg"></a>
</p>

<p align="center">
  <img src="assets/thumbnail.png" alt="A glowing blue holocron projecting a network of light" width="440">
</p>

Holocron is a set of playbooks your coding agent follows instead of guessing. Each skill fits on one page and names when to use it, the procedure to run, the boundaries it will not cross, and the result you can inspect. Copy one folder and ask for it by name. There is no installer, no background process, and no configuration.

## Skills

| Skill | Use it when | You get |
| --- | --- | --- |
| [investigate](skills/investigate/SKILL.md) | You need to understand how code works, or why it was built that way. | A cited explanation that separates what the code does, what its authors said, and what is inference. |
| [verify](skills/verify/SKILL.md) | You need a change proven before it is called done. | Checks sized to the risk, recorded evidence, and coverage gaps stated in plain view. |
| [verification-skill](skills/verification-skill/SKILL.md) | A project needs a repeatable way to launch, drive, and prove its real app. | A project-local playbook plus a table of which user journeys were actually exercised. |
| [simplify](skills/simplify/SKILL.md) | Working code has become hard to follow. | A small, behavior-preserving readability change with the equivalence explained. |
| [step-back](skills/step-back/SKILL.md) | Fixes and workarounds keep piling up. | A decision brief that says whether to continue or change direction, and names the next check. |
| [write](skills/write/SKILL.md) | Technical prose needs drafting or a revision pass. | A document that keeps every fact, name, and caveat while dropping the filler. |
| [learn](skills/learn/SKILL.md) | The same problem keeps costing you time. | The smallest durable fix, or an honest recommendation to change nothing. |

`verify` checks today's change. `verification-skill` builds and maintains the project's reusable way to launch the app, drive user journeys, capture evidence, and clean up.

## Quick start

Copy a skill's folder into the skill directory your agent reads. From this checkout:

```sh
mkdir -p .opencode/skills
cp -R skills/verify .opencode/skills/
```

Then ask for it by name:

- "Use verify to plan checks for this cancellation fix, then run them after the edit."
- "Use investigate to explain the retry behavior and what its history tells us."
- "Use verification-skill to build a reusable way to exercise this CLI."
- "Use learn to decide whether this bug needs a regression test or lasting guidance."
- "Use simplify to untangle this module now that the tests pass."
- "Use step-back before adding another workaround for this flaky startup."
- "Use write to draft these release notes without losing the caveats."

If the agent does not pick up a new skill, restart it. If a skill with the same name already exists, review and merge deliberately rather than overwriting it. `simplify` and other common names may already be supplied by a plugin.

## Run it in any harness

Skills are folders with a `SKILL.md` file. Copy them into whichever location your host reads:

| Host | Project location |
| --- | --- |
| Claude Code | `.claude/skills/` |
| Codex | `.agents/skills/` |
| OpenCode | `.opencode/skills/` |

Mention the skill by name in your request, using the host's supported invocation mechanism. See [host compatibility](docs/compatibility.md) for the mappings, capability fallbacks, and current test limits.

## Why Holocron

Most skill collections grow until no one reads them. This one is kept small on purpose.

- **Seven skills, each earned.** A skill stays only if it changes how work gets done. Skills get cut as often as they get added.
- **Boundaries in writing.** Every skill states what it will not do. It preserves your edits, asks before external side effects, and reports blocked work instead of inventing evidence.
- **Proof over confidence.** `verify` and `verification-skill` connect claims to inspectable evidence, and a checker with a test suite keeps the collection verifiable.
- **Portable by design.** Procedures name capabilities, not one vendor's API. No skill requires another skill, a particular model, or a plugin.

## Design rules

- One skill solves one recurring task. General advice alone does not earn a skill.
- Procedures name capabilities, not a particular vendor's API or agent roles.
- Independent workers are optional. Missing access is a stated limitation, not a reason to invent evidence.
- Safety is part of each procedure. Preserve user edits, stay within scope, and get authorization for external side effects.
- No skill authorizes indefinite retries, automatic publishing, or new dependencies by default.

## What changed in this revision

This revision replaced an earlier ten-skill collection. `how` and `why` become `investigate`; verification planning and proof become `verify`; creation and maintenance share `verification-skill`; writing cleanup becomes `write`. Autonomous loops, swarm orchestration, and the one-line `bro` instruction are not part of the core. Old versions remain in Git history. This does not change skills already installed on your machine.

## Check a change

Python 3.10 or newer is sufficient. No third-party Python packages are needed.

```sh
python3 scripts/check_skills.py
python3 -m unittest discover -s tests -v
git diff --check
```

The checker validates skill inventory, metadata, required sections, and local links. Its tests exercise malformed fixtures. Neither establishes that an agent will follow the prose correctly. [Scenario reviews](docs/scenario-reviews.md) record a separate review of the contracts, not a cross-host execution certification.

When proposing a change, name the failure the skill addresses, keep its scope clear, and show what check or trial supports the change. Do not add a dependency merely to shorten the instructions.

## Credits and license

Holocron is MIT licensed. Its earlier collection adapted P-Stack by Lauren Tan and Ralph Loop by Cursor. This core rewrites and consolidates that material and draws design lessons from the locally reviewed Slim and Terax workflows. It does not bundle their tooling or promise their runtime behavior.

See [NOTICE](NOTICE) for upstream copyright notices and the distinction between retained derivations and historical material. See [LICENSE](LICENSE) for Holocron's license.
