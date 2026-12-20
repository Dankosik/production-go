---
name: go-engineering-craft
description: >-
  Deep Go modules, Deletion Test, Native-First, and shared vocabulary. Use when
  designing Go seams, sharing policy, pruning abstractions, or checking build
  glue.
license: MIT OR Apache-2.0
---

# Deep modules & caller obligations

Read the repo's `GLOSSARY.md` and relevant ADRs if present so package, type, and error names match the project's domain language.

Ask what a second caller will have to know. An abstraction that hides a hundred lines still leaks complexity if every caller must remember to check a lease, write a record, and invalidate a cache in order. Put that sequence inside the **owner** of the state it protects.

## Glossary

Use these terms consistently across Go design, implementation, and review:

- **Deep module**: significant behavior and failure handling behind a small interface at a clean **seam**.
- **Seam**: the location where callers and tests observe behavior without reaching inside. _Avoid_: overloaded "boundary" for module or test seams (reserve "trust boundary" for security).
- **Caller contract**: every guarantee a caller relies on—signature, zero-value behavior, error matching, memory lifetime, concurrency, and cleanup. _Avoid_: narrow "API" when referring to the full contract.
- **Owner**: the single package, type, or transaction responsible for enforcing an invariant and its state transitions.

## Principles

- **Native-First.** Check the current package and its callers first, including the error path. Reuse an operation that already makes the right promise in the project, standard library, platform, database, or resolved modules (call the Skill tool with `go-dependencies` to verify what builds). For unfamiliar or consequential designs, inspect how a mature implementation handles the same failure or ownership problem. Borrow only what fits the local constraints.
- **Locality.** Trace an invariant through constructors, decode, restore, replay, and sibling commands. Converge on one **owner** when two paths share a policy; keep visually similar loops separate when their policies can diverge independently. Carry the validated value directly into the effect.
- **Deletion Test.** Inline the layer in a real caller. What decision, invariant, or knowledge of the representation would the caller have to reconstruct? Even one caller can justify a module that owns a domain rule, ordering, cleanup, or driver semantics. Remove pass-through wrappers, mock-only interfaces, and superseded paths together with their callers, options, and docs. Keep published contracts compatible.
- **Design It Twice.** For a package boundary, public **caller contract**, database schema, wire format, or recovery protocol that would be costly to reverse, compare two materially different designs in separate read-only passes against the same caller and failure. Which gives callers more capability with fewer obligations, keeps a policy change in one place, and leaves a recoverable state after failure or cancellation? Prefer the simpler design when those answers agree.

## Build and verification glue

- Invoke native commands (`gofmt`, `go vet`, `go test`, configured linters) directly.
- Add a script only when closing a concrete gap native tooling misses (such as extracting runnable Go examples from Markdown).
- Validate scripts, CI, and build glue with native validators, real inputs, and live smoke runs—skip unit, grep, or mock tests on scripts, CI, or test helpers, and remove fixtures that exist only for them.
- Promote recurring deterministic defects into a linter or analyzer rule with a failing fixture rather than prose.

## Done when

Every touched capability exposes one stable **seam** where callers can invoke and recover, superseded paths are deleted, and a check at that seam can falsify the **caller contract**.
