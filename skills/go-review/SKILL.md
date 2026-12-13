---
name: go-review
description: >-
  Independent read-only review of a Go diff, PR, design or package. Judge task compliance and test sensitivity separately from invariants, responsibility and the Deletion Test.
license: MIT OR Apache-2.0
---

# Independent Go review

Start in a fresh read-only context with the original task, immutable base and candidate, paths, contract and raw verification results. No inherited discussion, author rationale or self-review. Read the actual callers, package and relevant [Go decisions](../go-coder/SKILL.md) and [engineering principles](../go-engineering-craft/SKILL.md). Do not edit. Use primary evidence. Avoid exploratory builds for a defect already established by source.

For an assigned axis read only that brief and return its judgment. A standalone review includes both. Preserve separate `## Axis 1` and `## Axis 2` sections in the assembled report. Never merge or re-rank findings across them.

- [Axis 1](references/contract.md) covers the request and whether tests would notice a broken promise.
- [Axis 2](references/invariants.md) covers production invariants and what clients must coordinate.

## Refutation

A blocking finding needs a file and line, reachable counterexample or two independently edited copies of one rule, and a minimal compilable remedy. Separate advisory suggestions. Omit taste and formatter trivia. The repair owner reproduces every confirmed defect in red before editing, keeps the regression and checks the fix against the Deletion Test. Refute false positives with direct evidence. Report unresolved authority to its owner.

Give each assigned axis an explicit result with evidence. End the assembled review with exactly one verdict. **FAIL** for any anchored blocker, **NEEDS_PARENT** for missing specification, policy, authority or decisive evidence without a proven blocker (name who can resolve it), **PASS** for zero blockers with sufficient evidence. Mark unrun checks `pending CI`. A supported PASS without edits is complete.
