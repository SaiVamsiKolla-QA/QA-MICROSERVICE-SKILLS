---
name: implement-spec
description: "Complete an authorized set of microservice tasks in dependency order while preserving existing work and reporting blocked tasks."
license: MIT
---

# Implement a task set

Read the specification, task IDs, blockers and current working state. Validate the graph before edits: missing IDs and cycles are unresolved planning errors. Use [to-tickets](../to-tickets/SKILL.md) if a large spec needs verifiable slices.

Work ready tasks using [implement](../implement/SKILL.md). Default to sequential execution in the existing checkout; parallel agents/worktrees are optional only when authorized and available. Never reset a checkout to align it. Coordinate shared-file ownership before parallel edits.

Track pending, blocked, implemented and verified separately in the existing task artifact or a concise local note. A green dependency enables its dependents; a policy blocker does not stop independent work. Rerun relevant checks after integrating changes, then use [code-review](../code-review/SKILL.md) for the combined scope.

Completion means each acceptance criterion is verified or explicitly reported incomplete with evidence and a concrete blocker. No automatic commit, branch publication, PR creation, issue closure or worktree deletion. Use [handoff](../handoff/SKILL.md) if the work must continue later.

[MIT license](../../../LICENSE).
