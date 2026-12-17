---
name: pr
description: "Draft a concise microservice PR description from the actual diff, requirements and verification; publish only when requested."
license: MIT
metadata:
  credits:
    author: "Dex Horthy"
    organisation: "Humanlayer"
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

# Prepare a reviewable PR

Read the actual diff and originating request. Follow the repository template where present. Describe the concrete trigger and resulting behavior, then the evidence needed to assess it. Scale detail to the change.

Include the relevant contract/API or test behavior, exact executed checks and observed outcomes, and material compatibility, migration or rollback constraints. A small before/after example or diagram can help; it is not mandatory. Keep failed, skipped and unrun coverage visible. Never invent a red-before result or successful hosted CI.

Use [code-review](../code-review/SKILL.md) for requested product review, or [qa-playwright-api-review](../qa-playwright-api-review/SKILL.md) for API test review. Prepare a local body/draft first. Creating a PR, adding reviewers, commenting, committing and pushing each require authorization in the current task scope. No visibility/settings changes.

Upstream credits: [CREDITS.md](CREDITS.md).

[MIT license](../../../LICENSE).
