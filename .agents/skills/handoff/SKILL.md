---
name: handoff
description: "Write a portable microservice QA or engineering handoff so a later session can continue from verified state."
license: MIT
---

# Transfer the current task

Use the supplied next-task focus. Record the accepted outcome, scope, current branch/base and changed files when available, decisions with sources, actual commands/results, unresolved questions and next action. Include only the next relevant skills, linked by path.

Reference requirements, specs, tickets and diffs rather than copying entire artifacts. Distinguish authored, executed and verified work. Preserve original failures and partial progress. Redact secrets and unnecessary personal data; a handoff is not new authority.

Follow the project's existing handoff location; otherwise save a uniquely named Markdown file in the OS temporary directory and report the absolute path. Verify pointers are accessible to the next session; portability may require an explicitly requested copy. Use [context-engineering](../context-engineering/SKILL.md) only for distinct source selection or stale-context work. No commit, push, context-clearing command or tracker write is implied.

[MIT license](../../../LICENSE).
