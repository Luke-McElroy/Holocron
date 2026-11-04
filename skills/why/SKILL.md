---
name: why
description: "Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds. Discovers available MCPs and queries each evidence category (source control, issue tracker, long-form docs, real-time chat, infrastructure observability, error tracking, product analytics warehouse) in parallel, then returns a cited read on decisions and tradeoffs. Use how for runtime behavior."
disable-model-invocation: true
---

# Why

Investigate the motivation and intent behind code. The companion `how` skill explains what the code does. `why` explains which forces shaped it.

## Delegation

Use sub-agents when your tool offers them, and give each one the tool access it needs. Include MCP servers. Read-only or ask-only modes often hide MCP access. Without it, the MCP-backed investigators and the synthesizer's citation checks stop working. Investigators still write nothing.

Match each worker's model and reasoning effort to its job. If your setup names models in a config file, use them. Otherwise, inherit the parent model.

If your tool has no sub-agents, run each investigator and then the synthesizer yourself, in order. Keep their notes separate.

## Operating posture

Act as a careful, cautious, and precise investigator. Be honest about what you know and what you infer. Read `references/epistemics.md` in full before you write the answer. The synthesizer must follow its confidence framework.

## Step 1. Understand the target and the question

The target is usually a piece of code, a pattern, a feature, or a named design decision. The question is usually a design rationale, a tradeoff, an edge case that motivated the code, an external constraint, dead code, or a broad history sweep.

If the target is vague, such as "why do we do it this way?" with no referent, guess from the conversation: open files, recent edits, the cursor position, and what was just discussed. State your interpretation briefly so the user can redirect you, then continue.

## Step 2. Establish the code anchor

Before you spawn investigators, collect this seed context:

- File paths and line ranges, plus key symbols (functions, classes, constants).
- The last few commits that touched the target.
- PR numbers from merge commits (the `(#1234)` pattern in the subject line).
- Linked ticket IDs.

Use these commands:

- `git blame -L <start>,<end> <file>` for the last commit that touched each line.
- `git log --follow -p -- <file>` for full history with patches, through renames.
- `git log --oneline -20 -- <file>` for recent commits with PR numbers visible.
- `git log -1 --format=%B <commit>` to extract PR numbers.
- `gh pr view <number> --json title,body,author,createdAt,mergedAt,labels,closingIssuesReferences,comments,reviews` for PR bodies and discussion on any substantive commit. Use your host's equivalent if you do not use GitHub.

Send this anchor to every investigator and to the synthesizer.

## Step 3. Spawn parallel investigators

Default to the full parallel investigation. The goal is a complete coverage map. Record each null result. Do not skip the search.

### Discovery

List the MCP servers your tool exposes. Map each one to one evidence category:

1. Source control history
2. Issue or ticket tracker
3. Long-form documents
4. Real-time team chat
5. Infrastructure observability
6. Error or exception tracking
7. Product analytics warehouse

Source control is always available through git and `gh`. For the other six, classify each server by its name, its instructions, its tool names, and its resource descriptions. If a server fits more than one category, choose the one that matches its primary evidence. Note ambiguous cases in the coverage map.

Start one investigator per category that has a matching server, all in one batch so they run at once. Each investigator owns exactly one tool or server. Do not give one agent several.

Each investigator's prompt combines:

- `references/investigator-prompt.md`, filled in.
- The category playbook `references/sources/<source>.md`, adapted from the examples in `references/source-playbook.md`.
- `references/sources/incident-postmortem.md`, if the target code looks defensive: null checks, retry logic, timeout handling, rate limiting, feature flags, egress guards, or OOM handlers.
- The code anchor and the user's original question.

### Investigator roster

Each category surfaces one kind of "why." Use this list to know what to expect, to name a gap when a category comes back empty, and to justify a skip in the rare case where a source is provably irrelevant.

1. **Source control** (git history, `gh` for PRs, code comments, tests). Always spawn it. It is the only guaranteed source. Best at *implementation rationale captured during review*.
2. **Issue or ticket tracker** (Linear, Jira, GitHub Issues, Plane, Shortcut). Best at *the product or business forcing function*. Strongest when the why comes from outside engineering.
3. **Long-form documents** (Notion, Confluence, Google Docs, Coda). Best at *design rationale written down before it became code*.
4. **Real-time team chat** (Slack, Discord, Microsoft Teams, Mattermost). Best at *deliberation that never reached a doc*. Important when the source control, ticket, and doc trail is thin.
5. **Infrastructure observability** (Datadog, New Relic, Honeycomb, Grafana, Splunk). Best at *infrastructure and runtime reality that motivated the code*. Strongest when the target reacts to an infra signal, such as timeouts, retries, rate limits, or circuit breakers.
6. **Error or exception tracking** (Sentry, Rollbar, Bugsnag, Airbrake). Best at *the exceptions that motivated defensive or corrective code*. Strongest for catch blocks, null guards, type checks, and retries.
7. **Product analytics warehouse** (Databricks, Snowflake, BigQuery, ClickHouse, dbt, Redshift). Best at *product and data reality that shaped the code*. Strongest for flag-gated code, experiment-driven ships, data migrations, and "where did this number come from" questions.

### When to skip an investigator

Skip only with an explicit, written justification. Record it in Sources Consulted. Two reasons are valid:

- **No server for that category.** Record it as a gap, not a choice: "Real-time team chat skipped. No matching MCP server was available, so the conversational record was not searchable."
- **The source is provably irrelevant.** "Probably irrelevant" does not count. Example: "Error tracking skipped. The target is a build-time script with no runtime code path."

You may answer inline, without investigators, only when the target is a single trivial commit whose PR description already contains the full answer. Confirm first that all seven category searches would be redundant. Say so explicitly. This should be rare.

## Step 4. Synthesize

Run one synthesizer. Give it:

1. Every investigator's findings, including null results and categories skipped with a reason.
2. The code anchor.
3. The user's original question.
4. `references/epistemics.md`.
5. `references/synthesizer-prompt.md`.

## Step 5. Present

Present the synthesizer's output. You may edit lightly for clarity or add context from the conversation. Do not rewrite the confidence language.

## Output format

Use the structure in `references/synthesizer-prompt.md`: The question, The code in question, What we found, What we can reasonably infer, Competing hypotheses, What we don't know, Sources consulted, and Confidence summary. Adapt it as needed, but keep the confidence tiers separate. Keep Sources consulted as one line per investigator. Include investigators that returned nothing or were skipped, with the reason.

If the user's question comes before a change to this code, convert the lineage findings into a Preserve, Change, Avoid, and Risk list. Use it to plan the change.

## Common failure modes

- **Recency bias.** Do not assume the most recent commit is authoritative. The current shape is often the buildup of many earlier decisions. Trace back.
