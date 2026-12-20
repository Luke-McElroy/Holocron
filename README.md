<p align="center">
  <img src="assets/holocron-landscape.png" alt="A blue holocron projecting illuminated records" width="100%">
</p>

<h1 align="center">
  <img src="assets/icon.png" alt="Holocron icon: a glowing blue crystal cube with metal bands" width="64" align="absmiddle">
  Holocron
</h1>

<p align="center">
  <strong>Eleven agent skills worth keeping.</strong><br>
  Short, plain, written by hand, and portable across Claude Code, Codex, and OpenCode.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-4fc3ff.svg"></a>
  <a href="#skills"><img alt="Skills: 11" src="https://img.shields.io/badge/skills-11-ffb84d.svg"></a>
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
| <img src="assets/skills/git-archaeologist.webp" width="120" alt="Git Archaeologist artifact"><br>[git-archaeologist](skills/git-archaeologist/SKILL.md) | You need to understand how code works, or why it was built that way. | A cited explanation that separates confirmed findings, documented rationale, unconfirmed risks, and inference. |
| <img src="assets/skills/fork-in-the-road.webp" width="120" alt="Fork in the Road artifact"><br>[fork-in-the-road](skills/fork-in-the-road/SKILL.md) | Requirements are ambiguous or multiple architectural paths exist. | Focused clarifying questions, two or three compared approaches with trade-offs, and a scoped design brief before coding. |
| <img src="assets/skills/trust-no-one.webp" width="120" alt="Trust No One artifact"><br>[trust-no-one](skills/trust-no-one/SKILL.md) | A change touches authentication, secrets, permissions, uploads, webhooks, or supply-chain boundaries. | Mapped assets, trust boundaries, prioritized threats, required controls, and concrete verification probes. |
| <img src="assets/skills/ducktective.webp" width="120" alt="Ducktective artifact"><br>[ducktective](skills/ducktective/SKILL.md) | A bug, crash, or test failure needs diagnosis before changing code. | A reproducible root-cause finding, a single-hypothesis check, and a minimal fix backed by a failing test. |
| <img src="assets/skills/show-me-the-receipts.webp" width="120" alt="Show Me the Receipts artifact"><br>[show-me-the-receipts](skills/show-me-the-receipts/SKILL.md) | You need a change proven before it is called done. | Checks sized to the risk, recorded evidence, and confirmed defects separated from coverage gaps. |
| <img src="assets/skills/test-drive.webp" width="120" alt="Test Drive artifact"><br>[test-drive](skills/test-drive/SKILL.md) | A project needs a repeatable way to launch, drive, and prove its real app. | A project-local playbook plus a table of which user journeys were actually exercised. |
| <img src="assets/skills/you-shall-not-merge.webp" width="120" alt="You Shall Not Merge artifact"><br>[you-shall-not-merge](skills/you-shall-not-merge/SKILL.md) | An agent-produced diff is ready to commit, push, open a pull request, or merge. | A concise review pack with fresh verification evidence and an explicit action-specific approval gate. |
| <img src="assets/skills/less-spaghetti.webp" width="120" alt="Less Spaghetti artifact"><br>[less-spaghetti](skills/less-spaghetti/SKILL.md) | Working code has become hard to follow. | A small, behavior-preserving readability change with the equivalence explained. |
| <img src="assets/skills/zoom-out.webp" width="120" alt="Zoom Out artifact"><br>[zoom-out](skills/zoom-out/SKILL.md) | Fixes and workarounds keep piling up. | A decision brief that says whether to continue or change direction, and names the next check. |
| <img src="assets/skills/docs-without-slop.webp" width="120" alt="Docs Without Slop artifact"><br>[docs-without-slop](skills/docs-without-slop/SKILL.md) | Technical prose needs drafting or a revision pass. | A document that keeps every fact, name, and caveat while dropping filler and AI-writing patterns. |
| <img src="assets/skills/never-again.webp" width="120" alt="Never Again artifact"><br>[never-again](skills/never-again/SKILL.md) | The same problem keeps costing you time. | The smallest durable fix for the failed defense, or an honest recommendation to change nothing. |

`show-me-the-receipts` checks a specific change. `test-drive` builds and maintains the project's reusable way to launch the app, drive user journeys, capture evidence, and clean up.

## Quick start

Copy a skill's folder into the skill directory your agent reads. From this checkout:

```sh
mkdir -p .opencode/skills
cp -R skills/show-me-the-receipts .opencode/skills/
```

Then ask for it by name:

- "Use show-me-the-receipts to plan checks for this cancellation fix, then run them after the edit."
- "Use git-archaeologist to explain the retry behavior and what its history tells us."
- "Use fork-in-the-road to compare two storage approaches before we edit the schema."
- "Use trust-no-one before adding this webhook and token refresh flow."
- "Use ducktective to isolate why the worker hangs on shutdown before patching it."
- "Use you-shall-not-merge to assemble a review pack before committing this diff."
- "Use test-drive to build a reusable way to exercise this CLI."
- "Use never-again to decide whether this bug needs a regression test or lasting guidance."
- "Use less-spaghetti to untangle this module now that the tests pass."
- "Use zoom-out before adding another workaround for this flaky startup."
- "Use docs-without-slop to draft these release notes without losing the caveats."

If the agent does not pick up a new skill, restart it. If a skill with the same name already exists, review and merge deliberately rather than overwriting it. Plugins may supply skills with similar names; review those before merging too.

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

- **Small on purpose, every skill earned.** A skill stays only if it changes how work gets done. Skills get cut as often as they get added.
- **Boundaries in writing.** Every skill states what it will not do. It preserves your edits, asks before external side effects, and reports blocked work instead of inventing evidence.
- **Proof over confidence.** `show-me-the-receipts` and `test-drive` connect claims to inspectable evidence, and a checker with a test suite keeps the collection verifiable.
- **Portable by design.** Procedures name capabilities, not one vendor's API. No skill requires another skill, a particular model, or a plugin.

## Design rules

- One skill solves one recurring task. General advice alone does not earn a skill.
- Procedures name capabilities, not a particular vendor's API or agent roles.
- Independent workers are optional. Missing access is a stated limitation, not a reason to invent evidence.
- Safety is part of each procedure. Preserve user edits, stay within scope, and get authorization for external side effects.
- No skill authorizes indefinite retries, automatic publishing, or new dependencies by default.

## What changed in this revision

This revision replaced an earlier ten-skill collection. `how` and `why` become `git-archaeologist`; verification planning and proof become `show-me-the-receipts`; creation and maintenance share `test-drive`; writing cleanup becomes `docs-without-slop`. Autonomous loops, swarm orchestration, and the one-line `bro` instruction are not part of the core. Old versions remain in Git history. This does not change skills already installed on your machine.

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

Holocron is MIT licensed. Its earlier collection adapted P-Stack by Lauren Tan and Ralph Loop by Cursor. This core rewrites and consolidates that material and draws design lessons from the locally reviewed Slim and Terax workflows as well as Spellbook and Superpowers. It does not bundle their tooling or promise their runtime behavior.

See [NOTICE](NOTICE) for upstream copyright notices and the distinction between retained derivations and historical material. See [LICENSE](LICENSE) for Holocron's license.
