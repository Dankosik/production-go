---
name: go-deliver
description: >-
  Multi-branch competitive delivery for high-stakes Go seams with isolated
  clones, adversarial testing, mutation triage, and independent review.
license: MIT OR Apache-2.0
disable-model-invocation: true
---

# Multi-branch Go delivery (coordinator)

Only the coordinator reads this sequence. Use it for high-stakes, costly-to-reverse Go seams with competing internal designs, or when multi-branch delivery is explicitly requested. For standard single-workspace Go changes, call the Skill tool with `go-coder`.

Record the original goal, integration base SHA, starting HEAD, and scope before starting. Preserve unrelated workspace work.

## Subagent isolation rules

Dispatch every phase via native harness agents in a **fresh context window** (do not fork parent conversation history). Send one phase assignment at a time containing ONLY:
- Original task and frozen **caller contract**
- Immutable base and input SHAs, absolute clone path, and allowed write paths
- Applicable repo constraints, the single phase brief, and required output format
- Names of domain skills to call via the Skill tool when relevant

Omit later rubrics, prior deliberations, competing branches, and author rationale so each phase stays independent. If fresh contexts, parallel execution, or isolated clones are unavailable, report the missing phase explicitly and arrange a real handoff—self-review cannot substitute.

## 1. Freeze the caller contract

When the public API, schema, or wire contract changes:
1. Run [references/contract-skeleton.md](references/contract-skeleton.md) in a fresh context to produce a compiling zero-logic skeleton (`panic("unimplemented")` bodies).
2. Hand that skeleton to a fresh read-only [references/contract-critic.md](references/contract-critic.md).
3. Resolve confirmed findings and re-verify before committing `contract_sha`.

If no public contract changes, starting HEAD is `contract_sha`. If the contract changes later, reopen Phase 1 and invalidate dependent evidence.

## 2. Implement candidates

- **One natural internal design**: run single-branch **B** (production implementer → parallel test author + mechanism critic) and skip Branch A, peer suites, and selection.
- **Two viable competing internal designs**: launch **A** and **B** **in parallel** in separate share-nothing Git clones at the exact `contract_sha` (independent Git directories, files, outputs, and test resources; verify clean status and matching HEAD first). Assign each branch a concise opposing position on the consequential internal trade-off.
  - **Branch A (integrated)**: fresh [references/implementer.md](references/implementer.md) owns production + tests through green checks (call `go-testing`). Freeze green `A_sha`, then run one fresh read-only [references/mechanism-critic.md](references/mechanism-critic.md) on it. Repair confirmed defects with red regressions and regain green.
  - **Branch B (separated)**: fresh [references/implementer.md](references/implementer.md) owns production only and commits compiling `impl_sha`. On `impl_sha`, launch a fresh [references/test-author.md](references/test-author.md) and a fresh read-only [references/mechanism-critic.md](references/mechanism-critic.md) **in parallel** (critic gets a clean separate copy). Verify [production freeze](references/evidence.md#freeze) on the test author's tree before any repair, keep genuine red tests, combine failures and findings into one repair pass, and regain green.

## 3. Cross-test, select & mutate

1. **Peer suites** (when both A and B ran): freeze both green SHAs and run [peer suites](references/evidence.md#peer-suites) in **both directions in parallel** across disposable copies for every affected package. Resolve build, setup, and missing-target issues before selecting; an empty or non-portable run is never a cross-pass.
2. **Select**: run one fresh read-only [references/selector.md](references/selector.md) on both clones and raw cross-runs. Keep the winning core intact, apply at most three compatible structural transfers (deleting replaced mechanisms), import valid counterexamples with minimal fixes, and preserve evidence before retiring the losing clone.
3. **Diff mutations**: call the Skill tool with `go-testing` to run diff mutations (`gremlins` or targeted manual mutations) against the integration base on every changed production package, triage every outcome, and re-run affected checks after repairs.

## 4. Maintainer revision (behavior frozen)

Commit the green candidate (`green_sha`) and capture the full test inventory (call `go-testing` for **verified test events**). Launch a fresh implementer in an isolated clone with [references/maintainer-revision.md](references/maintainer-revision.md) and the integration base diff.

Accept uncommitted edits only after verifying [test freeze](references/evidence.md#freeze), identical sorted test inventory, unchanged contract and behavior, and green workspace checks across required modules. Commit accepted edits, preserve exact receipts, then retire the scratch clone. Route any suspected behavior defect separately (red regression → fix → re-verify).

## 5. Independent review & final gate

- Call the Skill tool with `go-review` to run `Contract & Falsifiability` and `Invariants & Craft` **in parallel** in separate fresh non-forked read-only contexts on the assembled diff. Earlier critics cannot replace final review.
- Run project pre-push checks once on the final candidate plus scoped checks; reuse a receipt only for identical tree, base, command, scope, tags, dependencies, toolchain, and environment.
- Report edge fixes, structural edits (or code left intact), cross-test and mutation outcomes, review verdicts, and any pending evidence. No publishing or pushing authority is implied.
