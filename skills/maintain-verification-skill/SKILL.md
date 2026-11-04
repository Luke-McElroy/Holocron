---
name: maintain-verification-skill
description: "Periodic pass that keeps a project's verification skill and feature map accurate: parallel source readers per feature, one live session that drives every feature, and at most one PR of proven corrections. Use for 'maintain the verify skill', 'audit the verification skill', or after the app changed and the feature map may be stale."
---

# Maintain a verification skill

A feature map goes stale as soon as the app changes. This skill is the upkeep loop for a project verification skill, such as one made by the create-verification-skill skill. The unit of rigor is the feature. Cover every feature file from source, and drive every feature live. Do not check every sentence.

## Outcomes

Pick one, and say which:

- **clean**: every feature has source and live coverage, and nothing needs a change. No branch, no PR.
- **changed**: one PR ships proven doc, harness, or map corrections.
- **blocked**: coverage could not finish, or a proven fix could not ship safely. Say what blocked it.

## Edit scope

Edit only the verification skill's own folder: its SKILL.md, `features/`, and any harness scripts it owns. Never edit product code during a run. A behavior the map describes that the app no longer does is either doc drift (fix the map) or a product regression (report it, and do not hide it in the docs).

## Pass

0. **Locate the target.** Find the project verification skill: a skill with launch and drive sections and a feature map, usually a `verify-*` folder in the repo's skills directory. If several match, ask which one. If none match, stop and point to the create-verification-skill skill. Do not invent a target.

1. **Index hygiene.** Read the feature map README and list its sibling files. Fix missing, extra, duplicate, or dead entries. Keep this light, with no generated inventory.

2. **Source wave.** Start one read-only worker per feature file, all at once. Use sub-agents or background tasks if your tool has them. If it has neither, go through the features one at a time. Each worker explains how its user-facing feature works, from source. It flags likely doc drift with citations, and returns one short live-verification recipe. Workers never drive the app and never edit files. Each returns: feature summary, source entry points, likely drift or none, and one recipe.

3. **Reconcile.** Confirm every feature file has a returned summary. Merge overlapping recipes into as few app states as practical. Spot-check the cited drift, and do not re-prove clean claims. Scan recent changes for user-facing surfaces that the map lacks. Before you call a surface missing, require a concrete source path for it.

4. **Live pass.** Do this even when the source looks clean. The coordinator drives everything. Follow the verification skill's own launch model. Use one long-lived instance, driven in order, for servers and UIs. Use a fresh, isolated session per drive for short-lived CLIs. The skill's launch section decides, not this skill. Exercise every feature at least once. Keep three invariants for the whole pass, whatever fails:
   1. Never drive an instance you have not health-checked since it last did something surprising. Run doctor before the first drive, on each fresh session where sessions are the unit, and again after any failed drive. If doctor cannot see the failure, such as a wedged UI on a healthy process, reset to a known state or relaunch.
   2. Evidence survives every cleanup. Check it at its named location. Do not assume it.
   3. Nothing a drive started outlives that drive. Clean up residue from failed iterations, whether the session is stuck, exited, or shared. For a shared instance, clean the residue and leave the instance running.

   If doctor fails because the skill has drifted, fix the skill within edit scope. Restart whatever the fix invalidated, and retry once. Only then call the pass blocked. A feature that cannot be reached is `verified-unreachable`. Name the concrete prerequisite (auth, entitlement, OS, external state) and the route you tried. If the map omits that prerequisite, that is drift. Re-drive any harness fix live before it ships. Run final teardown after the last drive, including those re-proofs, so nothing outlives the run. Evidence stays.

5. **Triage.** Sort each finding:
   - Wrong or missing user-POV description: doc drift. Fix it.
   - Working behavior that the harness cannot drive: harness gap. Fix it. Follow the same helper rules as the create-verification-skill skill: scripts are executable, and the skill body documents how to invoke them.
   - App behavior that is actually broken: product gap. Record it for the user and keep it out of this PR.

6. **Ship or stop.** For `changed`, make one PR of proven corrections. Re-read every changed file first. For `clean` or `blocked`, open no PR. Report the outcome and the coverage, plainly.

Keep short run notes in a scratch location: features covered, unreachable prerequisites, confirmed drift, and the outcome. Do not commit them.
