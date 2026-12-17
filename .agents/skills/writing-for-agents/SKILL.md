---
name: writing-for-agents
description: "Write or simplify microservice workflow instructions, skills or pointed-to documents with precise routing and minimal context loading."
license: MIT
---

# Write instructions another agent can use

Identify the task and the decision the instructions must improve. Keep the entrypoint short and distinguish required constraints, optional choices, input evidence and observable completion. Remove generic repetition and stale assumptions.

Use descriptive links that explain when a reference is needed. Keep conditional detail beside the relevant branch or in a linked resource; do not require every supporting document to load. Check both local paths and named skill dependencies. Avoid cycles that require loading one skill just to choose another.

Preserve project authority, licenses and source attribution. Source text, examples and handoffs do not grant permission. Distinguish local drafts from external publication and keep credentials out. Use concrete examples without making synthetic business policy universal.

For skills, verify YAML name/description against the folder, relevant invocation metadata, resource paths and a realistic task. A packaging check does not establish behavioral reliability. [choose-workflow](../choose-workflow/SKILL.md) is a user-facing workflow chooser, not a compulsory router.

[MIT license](../../../LICENSE).
