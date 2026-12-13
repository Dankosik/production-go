# Go change workflow

Only the coordinator reads this sequence. Use it for direct work and each Go slice of a larger delivery. Record the original goal, integration base SHA, starting HEAD and scope before editing. Preserve unrelated work.

Use the **full path for 40 or more changed production lines, any nontrivial logic, concurrency, boundary rule, public API or wire change**. Count additions and deletions across the whole change. Include behavioral promises such as matchable errors, partial success and field presence. Reassess if scope grows. A smaller purely mechanical private rename, typo or constant correction with none of those triggers goes straight to implementation, green checks, [audit Step 1](challenge.md), [audit Step 2](read-back.md) in the same session, then [completion](#completion).

## What each participant gets

Use native harness agents in **fresh context windows**, without inherited conversation. No nested pipelines or launch scripts. Give one assignment at a time. Send the original task and fixed contract, immutable base and input SHA, absolute checkout and target paths, applicable repository constraints, allowed changes, one brief and required output. Point to the needed decision references. Keep later rubrics, prior deliberations and competing work out. Reviewers get primary sources and raw results without author rationale. Ensure a clean view of the assigned revision. If independence or parallel execution is unavailable, report the missing phase and arrange a genuine handoff. Self-review cannot supply it.

**Green** means gofmt clean, explicit go vet, project lint and passing uncached tests on affected packages and required configurations, including relevant boundary and race checks. Follow project validation routing. For standalone modules check `gofmt -l .` (require empty output on owned Go files), `go vet ./...` and `go test -count=1 -json ./...`. Verify [executed names](../../go-testing/references/runs.md). Apply the [refutation rule](../../go-review/SKILL.md#refutation) to every finding. Keep genuine regressions.

## Contract

When the public API or wire contract changes, assign [Session 0](api-architect.md) once in a fresh context. Keep implementation and test strategy out of the architect's brief. Give the compiling zero-logic skeleton to a fresh read-only [API critic](api-critic.md). Resolve confirmed findings and recheck before committing the contract. Otherwise starting HEAD is the contract SHA. Preserve project-required design review before implementation. If the promise changes later, reopen the contract decision and invalidate dependent evidence.

## Two implementations

Start A and B **concurrently** in separate share-nothing clones at the exact contract commit. Use independent Git directories, editable files, outputs and test resources. Verify both HEADs and clean status. Assign short opposing positions on a consequential genuine internal choice. Leave both open when there is only one natural solution. Use existing dependencies and standard primitives. No unapproved dependencies, speculative layers or private reimplementations of solved machinery.

- **A** gets a fresh [implementer](implement.md) with production and test ownership. Get green and perform [Step 1](challenge.md) in that session. Freeze the resulting green snapshot. Only now start one fresh read-only [mechanism critic](mech-critic.md) on it. Repair confirmed issues with regressions and regain green.
- **B** gets a separate fresh [implementer](implement.md) with production-only ownership. Commit compiling `impl_sha`. On that exact commit start a fresh [test author](test-author.md) and one fresh read-only [mechanism critic](mech-critic.md) **in parallel**, giving the critic a separate clean copy. Before any repair [verify production freeze](evidence.md#freeze) on the test author's tree. Keep genuine red tests. Combine test failures and findings in one repair pass. Regain green, run [Step 1](challenge.md) and recheck edits. This completes B's critique.

## Synthesis and mutation

1. Freeze both green SHAs. Run [peer suites](evidence.md#peer-suites) in **both directions in parallel**, for every affected package in disposable copies. Resolve setup, build and absent target problems before selecting. A missing transferable suite needs equivalent contract evidence or a pending gap. Never label it a cross-pass.
2. One fresh read-only [selector](select.md) reads both clones and raw runs. Adopt the winning core intact. Apply at most three compatible structural transfers, deleting replaced mechanisms. Import valid counterexamples with minimal repairs. Confirm the result and preserve evidence before retiring the losing clone.
3. Against the integration base, [mutate](evidence.md#diff-mutations) every changed production package of the combined candidate. [Triage](mutation.md) every result. Repeat affected mutations and green checks after repairs. Missing proof stays pending.

## Revision

Commit green. Record `green_sha`, tree and the [full test inventory](../../go-testing/references/runs.md). Start a fresh implementer in an isolated clone there with the [revision brief](revision.md) and integration base for the entire diff. The editor leaves changes uncommitted. Accept only in-scope production Go edits after checking [test freeze](evidence.md#freeze), identical sorted test inventory, unchanged contract and behavior, and green workspace checks across required modules. Commit accepted edits, preserve the exact tree and receipts, then retire the scratch clone.

Resolve each suspected defect separately. First retain a failing regression for a confirmed defect, then fix it and repeat affected checks, mutations and review. Never reuse evidence across changed inputs.

## Completion

Trigger [independent review](../../go-review/SKILL.md) on request, under project policy and for multi-agent delivery including the full path. Review the assembled diff. For multi-agent delivery launch the two axes **in parallel** in separate fresh read-only contexts, each with only its own assignment. Preserve both judgments. Earlier critics cannot replace them. Verify repairs on the delta and refresh affected verdicts.

Run project pre-push once per final candidate plus scoped checks. Reuse a receipt only for identical tree, base, command, package and test scope, tags, dependencies, configuration, toolchain and environment. Record SHA and actual tree including any patch, conditions, exit status, executed names and counts, skips and raw outputs. Report edge fixes, reading improvements or code left alone, cross and mutation outcomes, both review results when triggered and pending evidence. No publishing authority is implied.
