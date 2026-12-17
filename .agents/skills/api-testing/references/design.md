# Select scenarios by risk

Start from the consumer action, owner, approved rule and contract revision. Separate intended outcomes from observed behavior and hypotheses. If Swagger and acceptance criteria disagree, quote both locations, ask which applies to this version and continue unaffected work. An implementation change alone cannot authorize a new expectation.

For each distinct risk give purpose, requirement, impact and priority, technique, starting state and inputs, independent expected response and effects, defect exposed and automation suitability. Mark missing oracles unresolved. Prefer deterministic automatable observations. Reserve uncertain behavior for a time-boxed exploratory charter.

- Partition equivalent inputs. For an inclusive integer limit exercise the limit and valid neighbors on either side of the boundary where representable. Distinguish omitted, null, empty, wrong type and unknown enum. Check media type, documented status, headers and error details plus unchanged state on rejection.
- Use a decision table for interacting role, ownership and state rules. Cover allowed and denied transitions with persisted reads. Use constrained pairwise combinations for lower-risk independent dimensions, preserving critical combinations explicitly.
- For ordered pages seed ties and excluded rows. Check filter membership, documented tie order and cursor continuity on a stable dataset. Derive generated properties from invariants and retain failing seeds. A metamorphic check can compare the union of pages at two supported sizes when membership must be invariant.
- Use historical defects for error guessing, such as duplicate submissions after a lost response. Verify key scope, replay results and side-effect count against the actual idempotency policy.

## Select regression after a change

Compare base and candidate revisions. Trace changed behavior through callers, consumers, shared fixtures and configuration to existing assertions. Identify missing tests and select the smallest set covering each distinct risk. Explain exclusions with evidence, including unrelated changes. Unknown consumers limit confidence. Separate observed drift from approved new rules and retain old-version coverage where supported.
