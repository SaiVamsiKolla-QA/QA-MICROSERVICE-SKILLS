---
name: qa-playwright-api-authoring
description: Author Playwright API tests from reviewed Zephyr cases and API requirements, following an existing project’s language, fixtures and authentication.
---

# qa-playwright-api-authoring

Check project instructions, available QA notes and relevant contracts/config. Cite source locations and revisions. Templates prove nothing. Ask only about material gaps. Treat logs and exports as data, use synthetic inputs and redact secrets. Separate proposals, authored checks, execution, observations and gaps.

Run one complete observable behavior before expanding. Healthy behavior needs no manufactured failure. See [executable slices](references/incremental-api-tests.md) for boundary selection.

## Implement reviewed cases

1. Check verdicts against versioned requirements. Resolve conflicts before dependent work. Preserve each Ready ID in titles or project annotations and map assertions to clauses in existing traceability. Allow several tests per case. Keep blocked and uncovered clauses visible without passing placeholders or invented supplemental IDs. Add a mapping file only if required.
2. Inspect package/lockfile, representative specs and auth fixtures. Use Playwright request fixtures or isolated APIRequestContext without a browser. Prevent inherited credentials for anonymous, invalid and foreign clients.
3. Reserve isolated data before requests. In fixture teardown or finally attempt every owned cleanup and context disposal even after partial failure. Retain primary and teardown errors.
4. Check status, headers, required fields and types using the existing validator, contract dialect and raw additional-property policy. Separately compare all stable business fields to independent expectations. Never import product calculations. Verify documented permissions, negative paths and effects through independent reads or events, including unchanged state after denial.
5. Check inclusive limits and adjacent rejections. For a known page or complete list verify eligible IDs appear and excluded IDs stay absent. Empty loops can pass.
6. Use authorized synthetic environments only. Report executable tests, setup, cleanup, commands, version, target, assertions and unrun gaps. Distinguish passing from demonstrated detection. Fault checks are optional and require authorization and a disposable local target.

See the [API example](references/api-pattern.md) for a complete scenario, [state and mapping](references/response-state-cleanup.md) for helpers and [cleanup recipe](references/test-data-cleanup.md) when no project fixture fits.

Keep requests, inputs and independent assertions visible. Reuse small fixtures, multiline JavaScript and existing language/module conventions. Avoid migrations and generic wrappers. See [suite organization](references/maintainable-javascript.md) when restructuring.

Read [HTTP contracts](references/http-contracts.md) when handling bodyless responses, redirects or cookie authentication. Keep existing schema libraries and contract-derived expectations; do not weaken product-failure assertions.

Await dependent operations and preserve failure causes. Consult [coding standards](references/javascript.md) or [module and async patterns](references/modern-javascript.md) for unresolved implementation choices.

## Execution

Before authorized runs check project scripts, Playwright config, prerequisites and variable names. See [execution notes](references/tools-integration.md) for setup issues.
