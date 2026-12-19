---
name: go-review
description: >-
  Two-axis Go review: Contract & Falsifiability vs Invariants & Craft. Use when
  reviewing a Go diff, PR, or package for bugs, weak tests, or Deletion Test
  issues.
license: MIT OR Apache-2.0
---

# Independent Go review

Read the repo's `GLOSSARY.md` and relevant ADRs if present. Run in a **fresh read-only context window** (do not fork parent conversation history). Start only from the task, immutable base and candidate revisions, target paths, caller contract, and raw verification outputs—omit author rationale and prior deliberations. Read actual callers and packages, stay strictly read-only, and skip exploratory builds for defects already proven in source.

When reviewing a substantive change, spawn both axes **in parallel** as separate fresh non-forked read-only subagents, each assigned only its own section. A standalone review runs both sections. Keep `## Contract & Falsifiability` and `## Invariants & Craft` separate in the assembled report; never merge or re-rank findings across axes.

## Contract & Falsifiability

*Can this pass while the caller contract is broken?*

- Compare the task and caller contract against the diff and real callers across decoding, operation, durable effect, response, schema, and metrics. Check scope, compatibility, swallowed errors, last acknowledged write, and retry state.
- Call the Skill tool with `go-testing` to audit test sensitivity: apply the `Mutation Mental Test`, inspect **verified test events** (executed names, filters, build tags, skipped subtests, mutation outcomes), and flag `implementation-coupled`, `tautological`, or `mock drift` tests.
- Verify suspicious names against the caller's actual contract before reporting a defect. Separate missing evidence from a proven failure.

## Invariants & Craft

*Who must now know the order, and what fails the Deletion Test?*

- Call the Skill tool with `go-engineering-craft`, plus each specialist skill matching the touched seams (`go-coder`, `go-concurrency`, `go-http-api`, `go-postgres`, `go-security`, `go-performance`, `go-dependencies`).
- Trace real callers, private constructors, zero values, decoding, restoration, and sibling transitions. Flag duplicated policy, pass-through wrappers, speculative exports, leftover superseded paths, and mock tests on scripts or helpers.
- Skip formatting and mechanical checks already enforced by `gofmt`, `go vet`, or repo linters.

## Refutation & verdict

- Every **blocking finding** must cite `file:line`, a reachable counterexample (or two diverging copies of one rule), and a minimal compilable remedy. List advisory suggestions separately.
- **Repair rule**: reproduce every confirmed defect in **red** before editing, keep the regression test, check the fix against the `Deletion Test`, and refute false positives with direct evidence. Route unresolved policy questions to their owner.
- Report an explicit result with evidence for each axis, then end with one overall verdict:
  - **`FAIL`**: any anchored blocking finding.
  - **`NEEDS_PARENT`**: missing specification, policy, authority, or decisive evidence without a proven blocker (name who resolves it).
  - **`PASS`**: zero blockers with sufficient evidence (mark unrun checks `pending CI`). A supported `PASS` with zero edits is complete.
