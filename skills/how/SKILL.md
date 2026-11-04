---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
disable-model-invocation: true
---

# How

Answer "how does X work?" questions. Explain the code the way a senior engineer would explain a subsystem to someone onboarding onto it. The reader should build a working mental model. The reader should not get an annotated copy of the source.

## Delegation

Use sub-agents when your tool offers them. Each spawn is a read-only worker with a fresh context. Tools name this differently, such as a Task tool, a sub-agent call, or a background worker. Use a fast model for explorers and your strongest model for the explainer. If your setup names those models in a config file, use them. Otherwise, inherit the parent model. Match each worker's reasoning effort and speed to its job.

If your tool has no sub-agents, run the same steps yourself, in order. Keep each step's notes separate, so the explainer step reads only the explorer findings.

## 1. Assess complexity

If the scope is ambiguous, state your interpretation and explore. The user can redirect you.

- **Simple** (one module, a small utility, or a narrow question such as "how does function X work"): skip the explorers. Run one explainer that explores and explains in a single pass. Build its prompt from `references/explainer-prompt.md`, without the explorer-findings section. Go to step 4.
- **Complex** (a subsystem across multiple files or services, a cross-cutting feature, or a full architectural overview): go to step 2.

When in doubt, take the simple path.

## 2. Explore (complex only)

Split the question into 2 to 4 angles. Each angle covers a distinct slice of the subsystem. Start all explorers in one batch. Give each one `references/explorer-prompt.md` with its angle filled in.

## 3. Synthesize (complex only)

When every explorer has finished, run one explainer. Build its prompt from `references/explainer-prompt.md` and fill in every explorer's findings.

## 4. Present

Present the explainer's output. Light edits for clarity or for context from the conversation are fine. Do not rewrite it.

## Output format

Use the sections defined in `references/explainer-prompt.md`, and drop any that do not apply: Overview, Key concepts, How it works, Where things live, and Gotchas.
