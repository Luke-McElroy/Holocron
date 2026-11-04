<p align="center">
  <img src="assets/holocron.svg" alt="A faceted crystal holocron on a plinth, with a faint beam of light rising from its tip" width="480">
</p>

# Holocron

Curated LLM skills for engineering, written by humans.

Holocron is a short list of agent skills that one person uses every day. Each skill is short, specific, and checked for the writing patterns that make AI output easy to spot. The collection grows slowly. Skills get cut as often as they get added.

## Why Holocron

Most skill collections are long. Many skills read like generic advice, and agents follow that advice without adding much. Holocron takes a narrower path.

- **Few skills.** A skill earns its place by changing how work gets done.
- **Plain writing.** Every skill passes the unslop pass before it lands.
- **Concrete instructions.** Numbers, mechanisms, and named tools beat general advice.
- **Short files.** Anything a reader would skip gets cut.

## Skills

| Skill | What it does |
| --- | --- |
| [unslop](skills/unslop/SKILL.md) | Removes AI writing patterns from any text, then rewrites it in plain language. |
| [create-verification-skill](skills/create-verification-skill/SKILL.md) | Generates a project-local skill that drives the app the way a user does and captures proof. |
| [swarm](skills/swarm/SKILL.md) | Fans out parallel workers, collects their results, and returns one report. |
| [ralph-loop](skills/ralph-loop/SKILL.md) | Runs an iterative loop that feeds the same task back until it is done. |
| [how](skills/how/SKILL.md) | Explains how a subsystem works, for onboarding or before a change. |
| [why](skills/why/SKILL.md) | Finds the reasons behind code, with each claim cited and gaps marked. |
| [bro](skills/bro/SKILL.md) | Restates the last message in plain language. |

Status: early. Seven skills so far, with more to come.

## Using a skill

Each skill is a folder that contains a `SKILL.md` file. To use one, copy its folder into the skills directory your agent reads. Restart the agent if it does not pick up the new skill.

Skills do not depend on each other. You can take one without the rest.

## Repository layout

```
skills/
  <skill-name>/
    SKILL.md             The skill itself
assets/                  Images used in this README
```

Every skill sits directly under `skills/`. There are no category folders.

Git tracks only the skills, this README, the README assets, and the `.gitignore` file. Everything else stays local.

## Writing a skill

Every skill in this repo follows four rules.

1. Open with what the skill does and when to use it.
2. Run the unslop pass on the finished text. The rules live in [the unslop skill](skills/unslop/SKILL.md).
3. Keep the skill short. Cut any part a reader would skip.
4. Create the skill as `skills/<skill-name>/SKILL.md`.

## Credits

Holocron builds on two public projects.

- [P-Stack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan. The unslop, create-verification-skill, swarm, how, why, and bro skills come from P-Stack. The copies here are shorter or adapted, except unslop, which is copied as-is. The reference templates under `how` and `why` are copied as-is too.
- [Ralph Loop](https://github.com/cursor/plugins/tree/main/ralph-loop) from Cursor, released under the MIT license. The ralph-loop skill comes from it.
- [Matt Pocock's skills](https://github.com/mattpocock/skills), released under the MIT license.

Both projects shaped how this repo is organized. Their source stays out of this repo, and the reference clones are gitignored.

## License

No license is set yet.
