<p align="center">
  <img src="assets/holocron-landscape.png" alt="A blue holocron projecting illuminated records" width="100%">
</p>

# Holocron

Seven skills for understanding code, proving changes, and keeping work small.

Holocron is a portable collection of agent playbooks, not an agent framework. Each skill has a specific trigger, a procedure, boundaries, and a result you can inspect. Use one without installing the rest.

## Skills

| Skill | Use it when | Expected result |
| --- | --- | --- |
| [investigate](skills/investigate/SKILL.md) | You need to understand current behavior or the reason behind it. | A cited explanation that separates observation, recorded intent, and inference. |
| [verify](skills/verify/SKILL.md) | You need to plan and prove a change. | Proportionate checks, recorded results, and explicit coverage gaps. |
| [verification-skill](skills/verification-skill/SKILL.md) | A project needs a reusable app-verification playbook, or its existing one has drifted. | A project-local playbook and a record of journeys actually exercised. |
| [simplify](skills/simplify/SKILL.md) | Working code is unnecessarily difficult to follow. | A scoped readability improvement with behavior-preservation evidence. |
| [step-back](skills/step-back/SKILL.md) | Fixes and workarounds keep accumulating. | A decision on whether to continue or change direction. |
| [write](skills/write/SKILL.md) | Technical prose needs drafting or revision. | A useful document that preserves meaning, precision, and uncertainty. |
| [learn](skills/learn/SKILL.md) | A recurring problem deserves a lasting fix. | The smallest justified test, code, guidance, or workflow improvement, or no change. |

`verify` checks today's change. `verification-skill` creates or maintains the project's reusable way to launch the app, drive user journeys, capture evidence, and clean up.

## Install only what you need

Copy a skill's complete folder into a skill location your agent reads. For example, from this checkout:

```sh
mkdir -p /path/to/project/.opencode/skills
cp -R skills/investigate /path/to/project/.opencode/skills/
```

Check for an existing skill with the same name before copying. Review and merge deliberately rather than overwriting it. `simplify` and other common names may already be supplied by a plugin.

Common project locations are `.claude/skills/`, `.agents/skills/`, and `.opencode/skills/`, depending on the host. See [host compatibility](docs/compatibility.md) for the intended mappings and current test limits. Mention the skill by name in your request, using the host's supported invocation mechanism. A skill folder does not create a slash command in every tool.

Example requests:

- "Use investigate to explain the retry behavior and what its history tells us."
- "Use verify to plan checks for this cancellation fix, then run them after the edit."
- "Use verification-skill to build a reusable way to exercise this CLI."
- "Use learn to decide whether this bug needs a regression test or lasting guidance."

No installer, background process, external service, or model-specific configuration is required by this collection. Individual tasks may require tools and access that the agent must check before acting.

## Design rules

- One skill solves one recurring task. General advice alone does not earn a skill.
- Procedures name capabilities, not a particular vendor's API or agent roles.
- Independent workers are optional. Missing access is a stated limitation, not a reason to invent evidence.
- Safety is part of each procedure. Preserve user edits, stay within scope, and get authorization for external side effects.
- No skill authorizes indefinite retries, automatic publishing, or new dependencies by default.

This revision replaces the earlier ten-skill collection. `how` and `why` become `investigate`; verification planning and proof become `verify`; creation and maintenance share `verification-skill`; writing cleanup becomes `write`. Autonomous loops, swarm orchestration, and the one-line `bro` instruction are not part of the core. Old versions remain in Git history. This does not change skills already installed on your machine.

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
