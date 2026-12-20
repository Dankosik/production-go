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

Read a real call and the line after it. On error, what can the caller still use, what has already been sent or committed, what must be released, and may the next call reuse that memory? Put those answers in the **caller contract**. Keep a plain loop or early returns when they already tell the full story.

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

Open only the branch you are deciding:

| When deciding | Read |
| --- | --- |
| Package layout, interfaces, wrappers, embedding, generics, exported documentation, compatibility | [references/packages.md](references/packages.md) |
| Zero values, fail-closed invariants, tri-state PATCH, overflow, decoding | [references/values.md](references/values.md) |
| Error wrapping (`%w` vs `%v`), partial results, error precedence, resume | [references/errors.md](references/errors.md) |
| Slice aliasing, `Scanner.Bytes`, backing-array retention, cleanup ownership | [references/lifetime.md](references/lifetime.md) |

## Core order

Validate before spending resources. Keep validation, mutation, and publication in real execution order, bind the validated value to the operation that consumes it, and leave rejected requests recoverable.
