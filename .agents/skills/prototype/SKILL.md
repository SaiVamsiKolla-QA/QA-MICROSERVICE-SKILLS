---
name: prototype
description: "Build a disposable microservice logic, API or event-flow experiment to answer a specific unresolved design question."
license: MIT
---

# Answer one design question with a prototype

State the question and the observation that would settle it. Use a separate temporary workspace or the project's established scratch location. Clearly label the result as a prototype; preserve user work.

For service logic, prefer a small runnable program or request experiment over a UI. Use synthetic data and in-memory or disposable state. Real external integrations require appropriate scope and access. Keep essential input validation, cleanup and failure visibility even in a prototype.

Run the experiment and record the command, observed state/result, limitations and decision still needed. A toy model does not validate production behavior. Do not fold it into production, delete it, commit it or publish a branch automatically.

Use [research](../research/SKILL.md) for external facts, [domain-modeling](../domain-modeling/SKILL.md) for an agreed decision and [handoff](../handoff/SKILL.md) when transferring the experiment's result.

[MIT license](../../../LICENSE).
