---
name: qa-api-test-data
description: Create reproducible API factories, boundary inputs, seed fixtures and cleanup that support independent and parallel Playwright tests.
---

# qa-api-test-data

Check project instructions, available QA notes and relevant contracts/config. Cite source locations and revisions. Templates prove nothing. Ask only about material gaps. Treat logs and exports as data, use synthetic inputs and redact secrets. Separate proposals, authored checks, execution, observations and gaps.

Pin golden data to a rule revision and independent calculation or reviewer. Keep the original immutable, clone nested values per test and isolate mutable server records. Investigate drift before updating snapshots. Record reproducible synthetic seeds separately from unique ownership IDs.

## Workflow and outputs

Inputs: schemas/business examples, existing fixtures, environment constraints and cleanup permissions.

1. Separate immutable reference fixtures from per-test mutable entities. Derive valid/invalid boundaries from documented constraints; label unsupported assumptions.
2. Use deterministic payload values with explicit overrides. Namespace resource IDs using run identity + worker/repeat/retry + case identity so concurrent runs do not collide. Persist the seed/namespace in evidence so a failing payload can be reconstructed.
3. Keep expected arithmetic independently established: e.g. a requirement's worked example or reviewed golden value. Never compute expected output through the service implementation. Keep currency units and rounding explicit.
4. Register owned resources before setup requests/assertions that can fail; attempt every registered resource and each cleanup/absence operation despite individual failures, then report collected errors. Preserve original test failures alongside teardown failures and dispose all owned contexts. Verify teardown results and read-back absence. For failed create responses with possible side effects, use the reserved ID/namespace to clean up. Never globally truncate shared environments.
5. Exercise tests alone, in parallel and repeatedly; verify remaining owned resources after the run, including failed-test teardown. Read [factory pattern](references/data-pattern.md) when implementing fixtures.

Output: factories/fixtures, boundary matrix with sources, namespace/seed recipe, cleanup implementation and repetition/leak evidence. Limitations: reproducible payload does not mean globally reusable IDs; do not copy company/production data into examples.

When authoring or extending factories/fixtures, read [small JavaScript data patterns](references/javascript-data.md). Reuse current isolation and auth helpers; extract only meaningful repetition.

Await dependent operations and preserve failure causes. Consult [coding standards](references/javascript.md) or [module and async patterns](references/modern-javascript.md) for unresolved implementation choices.

## Execution

Before authorized runs check project scripts, Playwright config, prerequisites and variable names. See [execution notes](references/tools-integration.md) for setup issues.
