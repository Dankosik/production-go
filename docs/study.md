# What should a Go caller be able to tell?

A report writer fails halfway through a row. The caller wants to resume. A count of complete rows sounds useful, yet the destination may already hold a prefix of the next row. Retrying from that count can duplicate bytes. Change the destination to a queue that accepts each item atomically and the same count becomes a valid resume position.

This distinction drives the [progress and errors examples](../skills/go-coder/references/errors.md). The package needs to say what a failure leaves behind. Sometimes an ordinary loop and a precise doc comment do the entire job.

## Which parts came from Production Rust?

The starting point was [Production Rust at 136e81c](https://github.com/Dankosik/production-rust/tree/136e81c089adf1ab898018f05862f4e64b9c57b9). Its [engineering principles](https://github.com/Dankosik/production-rust/blob/136e81c089adf1ab898018f05862f4e64b9c57b9/skills/engineering-craft/SKILL.md) ask where the caller's obligations would go if a layer disappeared. Its [workflow](https://github.com/Dankosik/production-rust/blob/136e81c089adf1ab898018f05862f4e64b9c57b9/skills/rust-coder/references/pipeline.md) separates contract design, implementation, attempts to falsify the result, readability and independent review.

The [Go coordinator](../skills/go-coder/references/pipeline.md) preserves that order and the different timing of criticism in the two implementations. Each fresh participant receives one assignment. Only the coordinator sees the whole sequence. [Intent-first instructions](https://github.com/Dankosik/intent-first-instructions/blob/dd5fe04de2652274cff199126d82df50b709ac42/SKILL.md) informed the division between decisions, role briefs and mechanical checks.

## Where Go changes the answer

[Go at Google](https://go.dev/talks/2012/splash.article) connects package boundaries to the cost of reading, building and changing large programs. Start with the expression the client types. A package named quota can offer Parse. The time package benefits from ParseDuration because the caller has several possible results in mind. [Package names](https://go.dev/blog/package-names) and [Code Review Comments](https://go.dev/wiki/CodeReviewComments#interfaces) are design advice. Existing clients and the [compatibility consequences](https://go.dev/blog/module-compatibility) still decide whether an edit is warranted.

- **Construction.** Private fields leave the [zero value](https://go.dev/ref/spec#The_zero_value) available. Compare a ready-to-use bytes.Buffer with an [invalid zero address](https://github.com/golang/go/blob/go1.27.4/src/net/netip/netip.go#L376-L390). A zero grant in the [quota example](../skills/go-coder/references/values.md) denies admission. The operation enforces that rule even for callers that never used a constructor.
- **Errors.** [Errors are values](https://go.dev/blog/errors-are-values) explains how a writer can retain the first failure. [The bufio tests](https://github.com/golang/go/blob/go1.27.4/src/bufio/bufio_test.go#L703-L722) check repeated flushes. The [Go 1.13 guidance](https://go.dev/blog/go1.13-errors) explains why a caller-supplied reader error may deserve wrapping while an internal storage error may require translation. Both the visible text and what a caller can match matter.
- **Lifetime.** [Scanner.Bytes](https://pkg.go.dev/bufio#Scanner.Bytes) permits reuse. Go's [documentation command](https://github.com/golang/go/blob/go1.27.4/src/cmd/go/internal/doc/pkg.go#L1185-L1193) formats the bytes immediately. A batch consumer reading after the next Scan needs stable storage. The [scanner implementation](https://github.com/golang/go/blob/go1.27.4/src/bufio/scan.go#L189-L207) explains why short input can hide the difference.
- **Completion.** [CancelFunc](https://pkg.go.dev/context#CancelFunc) requests a stop. The [memory model](https://go.dev/ref/mem#Goroutine_destruction) requires synchronization to observe completed work. The [rate limiter](https://github.com/golang/time/blob/v0.7.0/rate/rate.go#L232-L298) can return a reservation on cancellation. Its [test](https://github.com/golang/time/blob/v0.7.0/rate/rate_test.go#L553-L569) observes what the next customer can acquire.
- **Reuse.** In yq v4.53.6, [ReadDocuments](https://github.com/mikefarah/yq/blob/v4.53.6/pkg/yqlib/utils.go#L56-L88) initializes the supplied decoder. The [TOML implementation](https://github.com/mikefarah/yq/blob/v4.53.6/pkg/yqlib/decoder_toml.go#L33-L49) resets its finished flag. A [second document](https://github.com/mikefarah/yq/blob/v4.53.6/pkg/yqlib/all_at_once_evaluator_test.go#L58-L81) exposes any stale state. The requirement comes from the way this particular client reuses its decoder.

## What was exercised for 0.1.0?

The original study and the release use the same skill files. The release adds publication metadata, installation instructions and this summary. The [release assets](https://github.com/Dankosik/production-go/releases/tag/v0.1.0) include a separate study archive with the original Russian research and verification notes, the local distribution they describe, and the raw test events and patches. The scratch commit IDs in those notes identify disposable experiments outside this repository.

| Probe | Observation |
| --- | --- |
| Two toolchains on darwin/arm64 | Go 1.25.0 and 1.27.4 each passed eight named Markdown examples or tests and six module tests with the race detector. Four deliberate vet mistakes appeared on the expected lines. |
| Four fresh-context tasks | A typo stayed a one-word change. A public operation produced a compiling skeleton. A duplicate-record report produced a failing regression. A reviewer kept a direct loop with partial success. |
| Transfer across implementations | An external test used a symbol available only through export_test.go. After separating that private dependency, both directions ran the portable tests successfully. |
| Empty selection | A successful package event appeared with no test execution. The [event check](../skills/go-testing/references/runs.md) rejected the absent case and a skipped child with a passing parent. |
| Mutation sensitivity | [Gremlins v0.6.0](../lints/README.md) missed an equality change until a test supplied the limit itself. It produced no results for removing a byte snapshot. Reverting that expression manually made the retention test fail. |

The fresh-agent runs used local skill descriptions. They demonstrate feasible decisions in small projects. They did not measure comparative model quality or reproduce an entire production delivery. The experiments did not exercise a deployed database, pooler or remote application. See the [verification commands](../README.md#verify-this-distribution) to reproduce the package checks.
