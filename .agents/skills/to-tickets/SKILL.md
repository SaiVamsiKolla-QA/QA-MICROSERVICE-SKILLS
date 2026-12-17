---
name: to-tickets
description: "Split an agreed microservice specification or test plan into independently verifiable tasks with real blockers."
license: MIT
---

# Split work into verifiable tasks

Read the supplied plan and its unresolved decisions. Each task should deliver one observable behavior with its tests and cleanup, rather than all schemas then all tests. Infrastructure work may be a genuine prerequisite; avoid invented dependencies.

Use the existing task format or draft local Markdown. Each task contains a stable ID/title, deliverable, source requirements, acceptance checks, blocked-by IDs, and scope. Use source paths as navigational pointers and recheck them before implementation. Proposed work is not an approved Zephyr case.

Check that IDs are unique, blockers exist, the graph has no cycles, and each source acceptance criterion is assigned or explicitly deferred. A policy question blocks only dependent tasks. Show the ready tasks and remaining decisions. For a broad compatibility refactor, consider expand/migrate/contract instead of slices that individually break consumers.

Use [implement](../implement/SKILL.md) for one ready task or [implement-spec](../implement-spec/SKILL.md) for an authorized set. A local draft is sufficient; create external issues only when explicitly requested. Do not close a parent issue as part of drafting.

[MIT license](../../../LICENSE).
