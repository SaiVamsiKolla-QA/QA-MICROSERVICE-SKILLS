---
name: implement
description: "Implement a scoped product or tooling change from a microservice task; route API-only automation to the QA authoring skills."
license: MIT
---

# Implement a scoped change

Establish scope and acceptance criteria from the user's request or task. Read existing code, fixtures and actual package commands. Preserve unrelated work. Missing tracker configuration does not block local implementation.

For product code, use [tdd](../tdd/SKILL.md) when a meaningful regression or new behavior needs a test. For approved case automation use [qa-playwright-api-authoring](../qa-playwright-api-authoring/SKILL.md); for general API coverage use [api-testing](../api-testing/SKILL.md). Keep application edits within the requested scope.

Implement the smallest complete behavior, execute its relevant checks and iterate using observed failures. Preserve independent expected values, schema/permission/state checks and all owned cleanup. Do not weaken an oracle to pass. If setup blocks execution, report the prerequisite and continue independent work.

Before completion, inspect the focused diff against requirements and conventions; [code-review](../code-review/SKILL.md) supplies a detailed review when warranted. Report files, actual commands/results and unresolved coverage. Commit, push, deploy or update tickets only when explicitly authorized.

[MIT license](../../../LICENSE).
