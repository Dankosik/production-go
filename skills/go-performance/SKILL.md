---
name: go-performance
description: >-
  Measured Go profiling and benchmarks. Use when measuring latency, allocations,
  heap/RSS retention, or contention with benchstat or pprof.
license: MIT OR Apache-2.0
---

# Performance profiling & benchmarks

Fix the workload, baseline, target, and rollback threshold before changing code. Include the final byte for streaming clients, queue wait time under load, and identical failure mixes on both sides—a microbenchmark alone cannot prove service p99.

## Measure before optimizing

- **Comparable runs**: use optimized builds on matched hardware, Go versions, build tags, cgo, `GOMAXPROCS`, `GOMEMLIMIT`, and PGO profiles. Repeat and interleave base and candidate runs.
- **Package benchmarks**: start from `go test -run '^$' -bench '^BenchmarkName$' -benchmem -count=10 .`, confirm the named benchmark executed, compare distributions with `benchstat`, and report variance and profiler overhead.
- **Pick the right tool**:
  - CPU profile (`pprof`) → running CPU work.
  - Execution trace (`go tool trace`) → scheduling delays and goroutine blocking.
  - `mutex` and `block` profiles → lock and channel contention.
  - Escape analysis (`-gcflags=-m`) → unexpected heap escapes.
  - Memory profiles → distinguish allocated bytes (`alloc_space`), retained heap (`inuse_space`), and OS residency (on Linux, separate file-backed mappings from anonymous RSS; neither alone proves a leak).

For a confirmed hotspot, read [references/cost.md](references/cost.md) (allocations, GC tail retention, contention, buffering, binary size).

## Done when

Measured before/after evidence supports the added complexity while preserving cancellation, ordering, backpressure, memory bounds, and recovery; keep the simpler implementation whenever measurements cannot separate them, and state remaining hypotheses separately from measured effects.

[Go diagnostics](https://go.dev/doc/diagnostics)
