# Microservice QA skills

For QA engineers and SDETs who need to design API checks, automate approved cases or assess what a green run actually proves. The [39 entry points](.agents/skills/INDEX.md) include eleven QA specialists, one optional advisor, 20 engineering skills and seven productivity skills.

## Quick start

Open this checkout in Codex and try `$ask I have 2,900 passing tests. Which evidence should I review first? Advice only.` The advisor starts with the QA section of the index and checks the relevant installed skill before recommending one next step. Ask for implementation to have it carry out authorized work. On hosts without explicit skill invocation, point directly to the [instructions](.agents/skills/ask/SKILL.md).

| Goal | Start with |
|---|---|
| Select relevant sources or onboard a project | `$context-engineering` or `$qa-project-context` |
| Compare Swagger revisions, design async checks or select regression | `$api-testing` |
| Assess cases or implement approved ones | `$qa-zephyr-case-review` or `$qa-playwright-api-authoring` |
| Isolate data and cleanup | `$qa-api-test-data` |
| Audit suite confidence or inspect one Playwright spec | `$ai-qa-review` or `$qa-playwright-api-review` |
| Debug a reported software bug or refine a prompt | `$bug-hunter` or `$prompt-engineering` |
| Investigate a failed or flaky run | `$qa-api-failure-triage` |

## Local installation

For personal use keep this checkout and its [notices](LICENSE) together. From its root link selected folders into your personal Codex skills directory. Skip existing names and restart Codex if discovery needs refreshing.

```sh
mkdir -p ~/.agents/skills
for name in api-testing ai-qa-review; do
  target="$HOME/.agents/skills/$name"
  if [ ! -e "$target" ] && [ ! -L "$target" ]; then
    ln -s "$PWD/.agents/skills/$name" "$target"
  fi
done
```

For project-only use, copy selected folders under `.agents/skills/` and include applicable notices separately without overwriting project licenses. Keep the index beside the folders for routing. Include linked siblings you intend to use. For complete relative links including the root license use this checkout directly. Before adding local copies, put their exact paths (for example `/.agents/skills/api-testing/`) in the consuming repo’s `.git/info/exclude`. Verify with `git status --short`. Exclusions apply only to untracked files.

## Validate this checkout

Use Node.js >=22.12.0, npm and Python 3. Clear API_BASE_URL for the disposable local server. No browser install is needed.

The [Orders example](.agents/skills/qa-playwright-api-authoring/examples/orders/README.md) preserves runnable JavaScript request tests, isolated fixtures, cleanup and synthetic contracts. It is not a work-service test suite.

When copying or distributing skills, include the applicable notices from the root [LICENSE](LICENSE).

```sh
npm ci --ignore-scripts
npm run quality
npm run test:skills
npm run test:api
```

For actual QA, use the consuming project's commands, authentication and agreed requirements. Offline Zephyr normalization needs Python 3; other workflows use the consuming project's existing tools. No runner, installer, registry, context generator or evaluation system is needed.

`npm run test:skills` needs Python 3 and checks all 39 skill entrypoints, index coverage, local Markdown links, JSON resources and Zephyr normalization. These checks validate packaging and the normalizer, not agent behavior across every workflow.

## Use with a real microservice

Start with the consuming project's requirements/OpenAPI revision, existing request fixtures, authorized environment and actual command. Select the skill that matches the current task; these are entry points, not mandatory stages:

- Review exported cases: `Use qa-zephyr-case-review to review these Zephyr cases against these requirements and OpenAPI. Preserve the originals and identify ready cases and unresolved policy.`
- Implement approved cases: `Use qa-playwright-api-authoring to implement the Ready cases using our auth and cleanup fixtures. Run one complete behavior before expanding coverage.`
- Extend contract coverage without approved cases: `Use api-testing to cover the documented permission and boundary behavior for this operation. Keep business assertions and independent state checks visible.`
- Fix shared test-data lifetime: use qa-api-test-data. Review API automation with qa-playwright-api-review, or broader test quality with ai-qa-review. Investigate observed failures with qa-api-failure-triage.
- Onboard missing project facts with qa-project-context. Use context-engineering only when broad/stale context or a long-task handoff needs it.

For a change review try `$api-testing Compare these two Swagger revisions against the billing consumer. Return a regression plan only.` For direct review try `$qa-playwright-api-review Trace ZEP-101 to lab-v1 and report any unchecked persisted values. Read only.`

## Contributing and limits

Update the index and packaging expectations with entry point changes. Check a positive and a counterexample request, then run the checks above. Keep service policy external. The collection supplies design guidance for consumer contracts and performance. Provider verification and load measurements require a configured project and authorized target.

The advisor draws on [Matt Pocock’s routing design](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/ask-matt). [Pramod Dutta’s QA examples](https://github.com/PramodDutta/qaskills/tree/880116f8d846643248643dd2828b4bc26ceaeb7b/seed-skills) informed the comparison of fixtures, Pact and performance practices.

## Selected upstream integration

Adapted guidance covers observable service boundaries, executable test slices, dependency-aware clarification and concise handoffs. Selected guidance extends four QA skills. The engineering and productivity collections are also available as separate adapted skills alongside the eleven QA skills. License notices are consolidated in the root [LICENSE](LICENSE). Upstream plugin packaging, automatic issue-tracker setup and Git history are not imported.

Local archives under local-archive/, dependencies, reports, authentication caches and private environment files are ignored. Historical evaluation tooling is outside the active setup.

## Engineering and productivity workflows

The [skill index](.agents/skills/INDEX.md) lists each entry point by task. Use `$to-spec` and `$to-tickets` for planning; `$implement` or `$implement-spec` for scoped delivery; `$code-review` for product diffs and `$pr` for a PR draft. API automation still uses the eleven QA skills. A small task can start directly with its implementation or QA skill.

Use `$grill-me` for discussion, `$grill-with-docs` to record agreed terms, `$to-questionnaire` to draft stakeholder questions, `$wait-what` for a simpler explanation, `$handoff` to transfer work, `$teach` for practice and `$retro` for reflection. `$choose-workflow` helps choose a route when requested. The setup entry point is optional; there is no tracker or plugin prerequisite.

Keep project artifacts in the consuming project, and temporary trials outside this reusable skills repository. Follow only relevant links. Existing explicit-only invocation policies are preserved; local file links also let an agent read a skill directly when its host lacks a skill-call tool. External changes and Git publication require authorization.
