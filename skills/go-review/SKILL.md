---
name: go-review
description: >-
  Independent read-only review of a Go diff, PR, design or package. Judge task compliance and test sensitivity separately from invariants, responsibility and the Deletion Test.
license: MIT OR Apache-2.0
---

# Independent Go review

Start in a fresh read-only context with the original task, immutable base and candidate, paths, contract and raw verification results. No inherited discussion, author rationale or self-review. Read the actual callers, package and relevant [Go decisions](../go-coder/SKILL.md) and [engineering principles](../go-engineering-craft/SKILL.md). Do not edit. Use primary evidence. Avoid exploratory builds for a defect already established by source.

For an assigned axis execute only that section and return its judgment. A standalone review includes both. Preserve separate `## Axis 1` and `## Axis 2` sections in the assembled report. Never merge or re-rank findings across them.

## Axis 1

*Contract compliance and test falsifiability — can this pass while the request is broken?*

Compare the original promise with the assembled diff and real clients. Follow input through decoder, operation, durable effect, response, schema and metrics. Check scope, compatibility, swallowed errors, the last acknowledged write and the state on retry.

Apply the Mutation Mental Test: invert or delete each material guard mentally and name the test and independent expected value that must fail. Check the actual executed names, filters, tags, skipped subtests and mutation outcomes. Look for a mock replacing the boundary, a sleep replacing an event, or a test that derives the answer from the new code. A plausible reading of a name can guide the search; verify it against the caller's actual contract before reporting a defect. Distinguish missing evidence from a proven failure.

## Axis 2

*Production invariants, caller obligations and the Deletion Test — who must now know the order?*

Who coordinates step order, cancellation and recovery, and across how many callers is that knowledge duplicated? Trace the actual caller, private constructors, zero values, decoding, restoration and sibling transitions. Apply the Deletion Test to wrappers, duplicate policy, speculative exports, script layers and tests on infrastructure or helpers.

Challenge the boundaries actually touched. Can a retained slice alias change? Can an old worker release a new claim? Who joins producers and holds capacity during cancellation? Check blocking work under locks and pool leases. Follow a canceled commit, a rejected replay against a warm cache, tenant isolation, mounted authentication order, malformed input and diagnostic redaction. Check the applicable specialist contract and whether any superseded paths remain reachable.

## Refutation

A blocking finding needs a file and line, reachable counterexample or two independently edited copies of one rule, and a minimal compilable remedy. Separate advisory suggestions. Omit taste and formatter trivia. The repair owner reproduces every confirmed defect in red before editing, keeps the regression and checks the fix against the Deletion Test. Refute false positives with direct evidence. Report unresolved authority to its owner.

Give each assigned axis an explicit result with evidence. End the assembled review with exactly one verdict. **FAIL** for any anchored blocker, **NEEDS_PARENT** for missing specification, policy, authority or decisive evidence without a proven blocker (name who can resolve it), **PASS** for zero blockers with sufficient evidence. Mark unrun checks `pending CI`. A supported PASS without edits is complete.
