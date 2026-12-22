<p align="center">
  <img src="assets/holocron-landscape.png" alt="A blue holocron projecting illuminated records" width="100%">
</p>

<h1 align="center">
  <img src="assets/icon.png" alt="Holocron icon: a glowing blue crystal cube with metal bands" width="64" align="absmiddle">
  Holocron
</h1>

<p align="center">
  <strong>Eleven agent skills worth keeping.</strong><br>
  Short, plain, and portable across Claude Code, Codex, and OpenCode.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-4fc3ff.svg"></a>
  <a href="#skills"><img alt="Skills: 11" src="https://img.shields.io/badge/skills-11-ffb84d.svg"></a>
  <a href="#run-it-in-any-host"><img alt="Hosts: 3" src="https://img.shields.io/badge/hosts-3-9fdcff.svg"></a>
  <a href="#why-holocron"><img alt="Proof over confidence" src="https://img.shields.io/badge/proof-over%20confidence-3ddc84.svg"></a>
  <a href="https://github.com/Luke-McElroy/Holocron/actions/workflows/check.yml"><img alt="Check skills" src="https://github.com/Luke-McElroy/Holocron/actions/workflows/check.yml/badge.svg"></a>
  <a href="https://github.com/Luke-McElroy/Holocron/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/Luke-McElroy/Holocron.svg"></a>
</p>

<p align="center">
  <a href="#skills">Skills</a> &nbsp;·&nbsp;
  <a href="#quick-start">Quick start</a> &nbsp;·&nbsp;
  <a href="#run-it-in-any-host">Hosts</a> &nbsp;·&nbsp;
  <a href="#why-holocron">Why Holocron</a> &nbsp;·&nbsp;
  <a href="#check-a-change">Check a change</a>
</p>

<p align="center">
  <img src="assets/thumbnail.png" alt="A glowing blue holocron projecting a network of light" width="440">
</p>

Holocron is a set of playbooks your coding agent follows instead of guessing. Each skill fits on one page and states four things:

- when to use it
- the procedure to run
- the boundaries it will not cross
- the result you can inspect

Copy one folder and ask for it by name. There is no installer, no background process, and no configuration.

## Skills

| | | |
| :---: | :---: | :---: |
| <a href="skills/git-archaeologist/SKILL.md"><img src="assets/skills/git-archaeologist.webp" width="160" alt="Git Archaeologist artifact" style="border-radius: 10px;"></a><br><b>[git-archaeologist](skills/git-archaeologist/SKILL.md)</b><br><sub>You need to understand how code works, or why it was built that way.</sub> | <a href="skills/fork-in-the-road/SKILL.md"><img src="assets/skills/fork-in-the-road.webp" width="160" alt="Fork in the Road artifact" style="border-radius: 10px;"></a><br><b>[fork-in-the-road](skills/fork-in-the-road/SKILL.md)</b><br><sub>Requirements are ambiguous or multiple architectural paths exist.</sub> | <a href="skills/trust-no-one/SKILL.md"><img src="assets/skills/trust-no-one.webp" width="160" alt="Trust No One artifact" style="border-radius: 10px;"></a><br><b>[trust-no-one](skills/trust-no-one/SKILL.md)</b><br><sub>A change touches authentication, secrets, permissions, uploads, webhooks, or supply-chain boundaries.</sub> |
| <a href="skills/ducktective/SKILL.md"><img src="assets/skills/ducktective.webp" width="160" alt="Ducktective artifact" style="border-radius: 10px;"></a><br><b>[ducktective](skills/ducktective/SKILL.md)</b><br><sub>A bug, crash, or test failure needs diagnosis before changing code.</sub> | <a href="skills/show-me-the-receipts/SKILL.md"><img src="assets/skills/show-me-the-receipts.webp" width="160" alt="Show Me the Receipts artifact" style="border-radius: 10px;"></a><br><b>[show-me-the-receipts](skills/show-me-the-receipts/SKILL.md)</b><br><sub>You need a change proven before it is called done.</sub> | <a href="skills/test-drive/SKILL.md"><img src="assets/skills/test-drive.webp" width="160" alt="Test Drive artifact" style="border-radius: 10px;"></a><br><b>[test-drive](skills/test-drive/SKILL.md)</b><br><sub>A project needs a repeatable way to launch, drive, and prove its real app.</sub> |
| <a href="skills/you-shall-not-merge/SKILL.md"><img src="assets/skills/you-shall-not-merge.webp" width="160" alt="You Shall Not Merge artifact" style="border-radius: 10px;"></a><br><b>[you-shall-not-merge](skills/you-shall-not-merge/SKILL.md)</b><br><sub>An agent-produced diff is ready to commit, push, open a pull request, or merge.</sub> | <a href="skills/less-spaghetti/SKILL.md"><img src="assets/skills/less-spaghetti.webp" width="160" alt="Less Spaghetti artifact" style="border-radius: 10px;"></a><br><b>[less-spaghetti](skills/less-spaghetti/SKILL.md)</b><br><sub>Working code has become hard to follow.</sub> | <a href="skills/zoom-out/SKILL.md"><img src="assets/skills/zoom-out.webp" width="160" alt="Zoom Out artifact" style="border-radius: 10px;"></a><br><b>[zoom-out](skills/zoom-out/SKILL.md)</b><br><sub>Fixes and workarounds keep piling up.</sub> |
| <a href="skills/docs-without-slop/SKILL.md"><img src="assets/skills/docs-without-slop.webp" width="160" alt="Docs Without Slop artifact" style="border-radius: 10px;"></a><br><b>[docs-without-slop](skills/docs-without-slop/SKILL.md)</b><br><sub>Technical prose needs drafting or a revision pass.</sub> | <a href="skills/never-again/SKILL.md"><img src="assets/skills/never-again.webp" width="160" alt="Never Again artifact" style="border-radius: 10px;"></a><br><b>[never-again](skills/never-again/SKILL.md)</b><br><sub>The same problem keeps costing you time.</sub> | |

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

## Run it in any host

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

Holocron is MIT licensed. It is one person's opinionated take on agent skills, not a general-purpose collection. The selection draws on Lauren Tan's P-Stack, Matt Pocock's skills, and Spellbook by majiayu000, along with Slim, Terax, Superpowers, 100x-engineer-skill, and Andrej Karpathy's skills. Holocron keeps what earned a place here, cuts the rest, and rewrites the material in its own words. It bundles no tooling from those projects and promises none of their runtime behavior.

See [NOTICE](NOTICE) for upstream copyright notices and the distinction between retained derivations and historical material. See [LICENSE](LICENSE) for Holocron's license.
