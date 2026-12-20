---
name: go-testing
description: >-
  Falsifiable Go tests, vertical red-green slices, and Mutation Mental Test. Use
  when writing or auditing Go tests, synctest, fuzzers, test events, or
  mutations.
license: MIT OR Apache-2.0
---

# Falsifiable Go tests & Mutation Mental Test

Read the repo's `GLOSSARY.md` and relevant ADRs if present so test and fixture names match the project's domain language.

## Pre-agreed seams & vertical slices

- Name the **seams** under test before writing tests, with a one-line note on what each seam catches and misses. If the interface shape is unclear, call the Skill tool with `go-engineering-craft`.
- Work in **vertical slices**: write one failing test (**red**), implement the minimal code to pass (**green**), then move to the next slice. Keep refactoring separate for review.
- Keep the input, decisive event, and expected outcome visible together. Extract distracting setup so a reader can explain a failure without tracing a chain of helpers.

## Reject these test anti-patterns

- **Implementation-coupled**: tests private helpers or internal mocks and breaks on behavior-preserving refactors. Use external `package p_test` for public contracts; reserve same-package tests for private algorithms or unreachable internal limits.
- **Tautological**: computes expected values with the production formula. Derive expected results independently (known-good literals, worked examples, specification).
- **Mock drift**: boundary mocks return states the real dependency never produces. Test through real boundaries—mounted HTTP mux, loopback TCP for streaming/disconnects, isolated real DB/pooler for transactions.
- **Horizontal slicing**: writing all tests or all production code in bulk before seeing red-green feedback.

## Mutation Mental Test

For every material guard, ordering constraint, or defensive copy: mentally delete or invert it and name the exact assertion that turns **red**. When uncertain, apply that mutation in a disposable copy and watch the product test fail for the intended reason.

## Go testing mechanics

- **Caller-visible failure states**: test what a second caller observes after refusal, partial success, panic cleanup, or cancellation. Preserve assertions on money, bounds, isolation, authorization, redaction, and rollback.
- **Optional interface paths**: `io.Copy` prefers source `io.WriterTo` over destination `io.ReaderFrom`; wrap the source as `struct{ io.Reader }{src}` to isolate `ReaderFrom` and assert the promised effect.
- **Deterministic concurrency**: pass clocks and seeds directly to pure logic; coordinate goroutines with events or Go 1.25+ [`testing/synctest`](https://pkg.go.dev/testing/synctest) bubbles (`synctest.Wait` proves quiescence for in-memory waits; real sockets require their own synchronization).
- **Race, fuzz & examples**: run `-race` on concurrent paths; persist discovered fuzz failures as regression seeds; distinguish seed replay from timed fuzz campaigns. Remember a Go `Example` without an `// Output:` directive checks compilation only.
- **Build glue**: call the Skill tool with `go-engineering-craft` for scripts, CI, and test-helper validation.

## Branch references

Open only when entering that branch:

| Need | Read |
| --- | --- |
| Filtered runs, empty selections, skipped subtests, or test-freeze inventories (**verified test events**) | [references/runs.md](references/runs.md) |
| Diff mutations with Gremlins, manual targeted mutations, and outcome triage | [references/mutation.md](references/mutation.md) |

## Done when

Every modified invariant has an independent-expectation test at the seam making the promise, kills its `Mutation Mental Test`, and passes with **verified test events** (zero empty selections, zero hidden skipped subtests).
