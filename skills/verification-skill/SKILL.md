---
name: verification-skill
description: Create or maintain a project-local playbook for launching an app, driving user journeys, and preserving verification evidence.
---

# Verification skill

## When to use

Use when a project needs a repeatable way for an agent to operate and verify its real application, or when that playbook has drifted. For a single change with adequate existing tests, use those tests instead.

## Procedure

1. Choose **create** or **maintain**. Locate the project's existing verification playbook and skill discovery convention. Ask if several targets fit. Do not overwrite an existing playbook to start fresh.
2. Inspect startup commands, supported user interfaces, authentication, fixtures, and available driving tools. Check isolation for ports, profiles, data, and accounts. If the baseline is broken, report it; product repairs are a separate scope.
3. In create mode, write a project-local `verify-<app>/SKILL.md` and a `features/README.md` index linking a small initial set of user journeys. In maintain mode, compare each mapped journey with current source and identify changed entry points or prerequisites.
4. Ground the playbook in actual commands and selectors. Include these sections:
   - **Launch:** start an isolated usable instance, including required seed data. Define readiness, not just process liveness.
   - **Doctor:** check instance ownership, version, readiness, and access without changing state.
   - **Drive:** exercise supported user paths and observe their results and relevant side effects.
   - **Evidence:** name commands, transcripts, responses, screenshots, or state checks and where their output survives cleanup.
   - **Cleanup:** stop only owned processes and remove only owned temporary state, including residue from failed attempts.
5. For each feature, describe its purpose, prerequisites, route or command, driving steps, expected observable result, and known limitations. Helper scripts must have a documented invocation and work with the stated runtime.
6. Run the playbook. In create mode, prove at least one mapped journey end to end and label the remaining journeys untested. In maintain mode, cover every mapped feature unless the user explicitly limits the audit; show incomplete coverage separately.
7. After a surprising failure, health-check and restore a known state before another drive. Re-drive every changed helper or journey. Complete cleanup and confirm evidence still exists.
8. Classify findings as documentation drift, driving-tool gaps, or product regressions. Correct only playbook-owned files within the authorized scope. Report product regressions instead of changing expectations to hide them.

## Boundaries

- Do not drive the user's active instance or real accounts without authorization. If isolation or access is unavailable, stop the affected journey and report the prerequisite.
- Do not install new dependencies, repair product code, create branches, commit, push, or publish a PR unless authorized for that operation.
- Never call an unreachable journey verified. Record what was attempted and what prevented it. A stand-in environment only proves the behavior exercised there.
- Avoid storing credentials, private responses, or unnecessary personal data in fixtures and evidence. Scrub sensitive evidence before sharing it.

## Result

Return the playbook changes and a feature coverage table with evidence locations. Use **clean** for a complete maintenance audit needing no changes. Use **changed** for a new playbook proved on at least one journey, or for proven maintenance corrections. Use **blocked** when required coverage cannot finish. In create mode, the untested initial journeys are declared limits, not a completed full audit. A maintenance run with required journeys untested is blocked even if it also contains useful corrections.
