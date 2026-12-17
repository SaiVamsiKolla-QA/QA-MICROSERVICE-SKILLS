---
name: code-review
description: "Review a product or tooling diff for requirement correctness and documented code standards; route detailed API automation reviews to QA review."
license: MIT
---

# Review a diff against behavior and standards

Resolve the requested base and scope. If reviewing current local work, inspect both staged and unstaged changes plus intended untracked files; HEAD-only comparisons omit them. For a branch use the requested comparison, often its merge-base. An empty diff is a result, not a reason to invent findings.

Read the relevant requirement/spec and repository conventions. If no spec exists, report that behavior compliance is unverified; still review available code. No tracker is required. For API automation, use [qa-playwright-api-review](../qa-playwright-api-review/SKILL.md) rather than running duplicate generic and QA reviews by default.

Review two concerns, sequentially by default:

- Behavior: missing/incorrect requirements, unauthorized state changes, error handling, compatibility and out-of-scope additions.
- Maintainability: clear names, awaited work, small responsibilities, useful causes, isolation and cleanup. Flag duplication or abstraction only with concrete cost; syntax preference is not a defect.

Give severity, file/line, source expectation, evidence, impact and a concrete correction. Separate static findings from demonstrated failures. Run scoped existing checks when possible and retain failures. A zero-finding review is valid. Review alone does not authorize edits, commits or external comments. Use [pr](../pr/SKILL.md) when a PR draft is requested.

[MIT license](../../../LICENSE).
