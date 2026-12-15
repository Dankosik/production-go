---
name: go-coder
description: >-
  Use for every Go code change, from a private rename to a new package, exported API, wire format or refactor. Decide the change path, shape caller contracts, handle partial results and manage shared data.
license: MIT OR Apache-2.0
---

# Read the call and the next line

Can the caller use the result on error? Has anything been sent? May the next call reuse that memory? Put the answer where the caller needs it. Keep a direct loop or a few early returns when they already tell the whole story.

**Coordinating a change?** Open the [change workflow](references/pipeline.md) before editing, including for small fixes. **Assigned a phase?** Use only your brief, contract, primary sources and matching craft references. Leave coordination and other roles closed. A review or investigation alone grants no write access.

## Before editing

Follow the project's engineering and validation policy. For a new mechanism or boundary use [Go engineering craft](../go-engineering-craft/SKILL.md). Check [resolved dependencies](../go-dependencies/SKILL.md) before writing a utility. Open the matching rules. Follow their runnable examples only for the specific failure or API you need to check.

| When deciding | Read |
| --- | --- |
| Where an operation belongs, how a call reads, what a wrapper exposes, who needs an interface or type parameter | [Package and caller](references/packages.md) |
| Which states can be built, including zero, missing fields and decoded input | [Representing a rule](references/values.md) |
| What has succeeded, which error wins and what callers can match | [Progress and errors](references/errors.md) |
| Whether bytes may escape, who closes or flushes, when cleanup is owed even on error | [Data lifetime](references/lifetime.md) |
| Who can still send, commit or release capacity after cancellation | [Concurrency](../go-concurrency/SKILL.md) |
| A request, durable change or trust decision | [HTTP](../go-http-api/SKILL.md) · [PostgreSQL](../go-postgres/SKILL.md) · [Security](../go-security/SKILL.md) |
| How to disprove a promise, explain a failure or measure a cost | [Testing](../go-testing/SKILL.md) · [Debugging](../go-debugging/SKILL.md) · [Performance](../go-performance/SKILL.md) |

Validate before spending the resource. Keep validation, mutation and publication in their real order. Bind the checked value to the operation that uses it. Keep a rejected request recoverable. A shorter expression earns nothing if it obscures the last successful effect.
