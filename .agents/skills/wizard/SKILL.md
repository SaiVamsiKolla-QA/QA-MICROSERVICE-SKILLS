---
name: wizard
description: "Prepare a safe human-run checklist or shell helper for manual microservice setup steps that the agent cannot complete."
license: MIT
---

# Prepare a manual setup procedure

Identify the specific human-only prerequisite and actual target environment. Prefer a concise checklist for one or two steps; create a shell helper only when repeated manual input justifies it. Verify current commands/UI against primary sources rather than inventing dashboard paths.

For each step explain the action, value it produces, destination and whether it is secret. Capture secrets through a hidden local prompt or existing secret tooling; never request them in chat or print them. Validate variable names and quoting, avoid eval, preserve existing files and use restrictive permissions for secret files.

Create scripts in the consuming project's chosen scratch location. Check shell syntax with bash -n and use an existing shell linter if available. Test with synthetic inputs in a temporary workspace; separate syntax checks from live setup claims. Do not execute live provisioning, secret updates or irreversible actions without explicit authorization.

Report how to run it, effects and remaining manual steps. [research](../research/SKILL.md) can establish missing facts; [handoff](../handoff/SKILL.md) can preserve the non-secret completion state. No bundled installer or script library is required.

[MIT license](../../../LICENSE).
