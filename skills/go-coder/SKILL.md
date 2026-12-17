---
name: go-coder
description: >-
  Use for every Go code change, from a private rename to a new package, exported API, wire format or refactor. Covers caller contracts, error wrapping, interfaces, generics, zero values, slice aliasing, partial results and cleanup.
license: MIT OR Apache-2.0
---

# Go changes — caller contract & ownership

Read the call and the next line. Can the caller use the result on error? Has anything been sent? May the next call reuse that memory? Put the answer where the caller needs it. Keep a direct loop or a few early returns when they already tell the whole story.

**Small mechanical edit** (private rename, typo, constant) with unchanged contract: edit directly, verify green (`gofmt`, `go vet`, uncached `go test -count=1`), and check the diff. **Substantive change, workflow gates, or delegation?** Open the [change workflow](references/pipeline.md) before editing. **Assigned a phase?** Use only your brief, contract, primary sources and matching craft references. Leave coordination and other roles closed. A review or investigation alone grants no write access.

## Before editing

Follow the project's engineering and validation policy. For a new mechanism or boundary use [Go engineering craft](../go-engineering-craft/SKILL.md). Check [resolved dependencies](../go-dependencies/SKILL.md) before writing a utility. Open the matching rules. Follow their runnable examples only for the specific failure or API you need to check.

| When deciding | Read |
| --- | --- |
| Package boundaries, interfaces, wrappers, embedding, generics, doc comments | [Packages, interfaces & wrappers](references/packages.md) |
| Zero values, private-field invariants, PATCH presence, overflow, decoding | [Zero values & invariants](references/values.md) |
| Error wrapping (`%w` vs `%v`), `errors.Is`/`As`, partial progress, resume | [Errors & partial progress](references/errors.md) |
| Slice aliasing, `Scanner.Bytes`, backing-array retention, close/flush cleanup | [Slice aliasing & cleanup](references/lifetime.md) |
| Goroutines, cancellation, channels, locks, shutdown, capacity release | [Concurrency](../go-concurrency/SKILL.md) |
| HTTP handlers/clients, PostgreSQL/RLS/retries, auth/SSRF/redaction | [HTTP](../go-http-api/SKILL.md) · [PostgreSQL](../go-postgres/SKILL.md) · [Security](../go-security/SKILL.md) |
| Falsifiable tests, root-cause diagnostics, benchmarks & profiling | [Testing](../go-testing/SKILL.md) · [Debugging](../go-debugging/SKILL.md) · [Performance](../go-performance/SKILL.md) |

Validate before spending the resource. Keep validation, mutation and publication in their real order. Bind the checked value to the operation that uses it. Keep a rejected request recoverable. A shorter expression earns nothing if it obscures the last successful effect.
