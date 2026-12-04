# Host compatibility

The skill procedures are host-neutral. Installation locations and invocation are host features, not behavior implemented by Holocron.

| Host | Intended project location | Capability mapping |
| --- | --- | --- |
| Claude Code | `.claude/skills/<name>/SKILL.md` | Load through the host's skill mechanism. Use available read-only tools and optional workers. |
| Codex | `.agents/skills/<name>/SKILL.md` | Load through the host's skill mechanism. Use available read-only tools and optional workers. |
| OpenCode | `.opencode/skills/<name>/SKILL.md` | Load by skill ID through the host's skill mechanism. Use available read-only tools and optional subagents. |

These are intended mappings, not a claim that every workflow has been exercised in all three hosts. Check your installed host's documentation for supported paths, invocation, discovery, and permissions. Do not assume a slash command, shared agent name, API, or resume flag exists across tools.

## Capability fallbacks

- Without worker support, investigate serially. Never imply parallel coverage happened.
- Without version history or an authenticated code host, explain current source and mark historical intent unresolved.
- Without an app driver, credentials, or an isolated instance, report affected verification as blocked. Static inspection is not equivalent to a live journey.
- Without a reusable verification playbook, use existing focused checks before deciding to generate one.
- Without permission for a write or external action, return a proposal or blocked result rather than expanding permissions.

Each skill is standalone. No skill requires another skill from this collection, a particular model, an MCP server, or a plugin. Task-specific runtimes and test fixtures may still be necessary.

## Validation status

The repository has structural checks, checker regression tests, reviewed failure scenarios, and two narrow read-only agent trials described in [scenario reviews](scenario-reviews.md). Editing the repository from an OpenCode session does not establish runtime compliance with these skills. No end-to-end Claude Code, Codex, or OpenCode native skill-execution matrix has been completed for this revision.

Before claiming a host is tested, record its version, how the skill was loaded, the scenario inputs, observed actions, pass/fail criteria, and evidence. Recheck after changing behavior or host integration assumptions.
