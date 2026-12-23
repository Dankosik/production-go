---
name: go-coder
description: >-
  Go caller contracts and ownership. Use when editing Go code, designing
  exported APIs, or deciding error wrapping, zero values, slice aliasing, or
  cleanup.
license: MIT OR Apache-2.0
---

# Go caller contracts & ownership

Read the repo's `GLOSSARY.md` and relevant ADRs if present so package, type, and error names match the project's domain language.

## Engineering judgment

Read a real call and the line after it. On error, what can the caller still use, what has already been sent or committed, what must be released, and may the next call reuse that memory? Put those answers in the **caller contract**.

- Choose the simplest representation that makes the ordinary operation and recovery path clear. Give each domain decision one owner.
- Keep orchestration readable in execution order. Validate before spending resources, leave rejected input recoverable and carry the checked value into the write. Keep publication and cleanup visible. A plain loop or early returns often tell the full story.
- Judge a simplification by what becomes easier to verify. Can a reader see which writes survive a later failure or whether a request is safe to retry? Leave sound code alone when only preference remains.

## Choose the path

- **Small mechanical edit** (private rename, typo, constant, unchanged contract): edit directly, verify green (`gofmt`, `go vet`, uncached `go test -count=1`), and inspect the diff.
- **Substantive change** (features, refactors, bugfixes, contract or seam changes): read [references/pipeline.md](references/pipeline.md) before editing.
- **Multi-branch competitive delivery** (high-stakes irreversible seam with two viable internal designs): tell the user to run `/go-deliver` (user-invoked).
- **Assigned a phase inside `/go-deliver`?** Follow only your phase brief, frozen contract, primary sources, and matching decision references. A review or diagnosis grants no write access.

## Coordinate with other Go skills

Call the Skill tool directly (one skill per call) when entering these branches:

| Need | Skill |
| --- | --- |
| New mechanism, package design, shared policy, Deletion Test, Design It Twice | `go-engineering-craft` |
| Modules, MVS, `go.mod`/`go.work`/vendor, toolchain versions | `go-dependencies` |
| Writing or auditing tests, fuzzers, `synctest`, mutations | `go-testing` |
| Concurrency, HTTP, PostgreSQL, security, or profiling seams | `go-concurrency` · `go-http-api` · `go-postgres` · `go-security` · `go-performance` |
| Root-cause bug diagnosis or independent review | `go-debugging` · `go-review` |

## Core Go references

Read the references for the decisions you face:

| When deciding | Read |
| --- | --- |
| Methods vs functions, package layout, interfaces, wrappers, embedding, generics, exported documentation, compatibility | [references/packages.md](references/packages.md) |
| Domain representation, function signatures, option structs, bool flags, zero values, fail-closed invariants, tri-state PATCH, overflow, decoding | [references/values.md](references/values.md) |
| Error wrapping (`%w` vs `%v`), `panic`/`Must`, partial results, error precedence, resume | [references/errors.md](references/errors.md) |
| Borrowing, copying, ownership transfer, slice aliasing, `Scanner.Bytes`, backing-array retention, `defer` and shutdown cleanup | [references/lifetime.md](references/lifetime.md) |
