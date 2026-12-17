---
name: go-performance
description: >-
  Measure Go latency, throughput, allocations, heap retention, RSS, lock contention, startup and build costs with benchmarks, pprof and traces.
license: MIT OR Apache-2.0
---

# Performance profiling & benchmarks

Which wait or cost matters to the user? Fix the workload, baseline, target and rollback threshold first. Include the last byte for a streaming client, queue time for an overloaded service and the same failure mix on both sides. A microbenchmark cannot establish service p99.

Use optimized builds with comparable hardware, Go versions, tags, cgo, `GOMAXPROCS`, `GOMEMLIMIT` and PGO profiles. Repeat and interleave old and new runs. For a package benchmark, `go test -run '^$' -bench '^BenchmarkParse$' -benchmem -count=10 .` is a starting point. Verify the named benchmark actually ran. Compare distributions with `benchstat` when available. Report noise and profiling overhead.

Inspect CPU profiles for running work, execution traces (`go tool trace`) for scheduling and blocking, `mutex` and `block` profiles for contention, and escape analysis (`-gcflags=-m`) for unexpected heap escapes. Separate allocated bytes (`alloc_space`) from retained heap (`inuse_space`) and OS residency. On Linux distinguish file-backed mappings and anonymous RSS; neither alone proves a leak. Use matching symbols and comparable optimized binaries.

For a measured hotspot read [allocation, GC retention & contention](references/cost.md). Preserve cancellation, ordering, backpressure, memory bounds and recovery. Keep the simpler code if the data cannot distinguish them. State the remaining hypothesis separately from measured effects.

[Go diagnostics](https://go.dev/doc/diagnostics)
