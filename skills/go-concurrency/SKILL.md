---
name: go-concurrency
description: >-
  Go goroutine ownership and synchronization. Use when designing or auditing
  goroutines, cancellation, locks, channels, timers, or shutdown.
license: MIT OR Apache-2.0
---

# Concurrency, cancellation & goroutine ownership

Keep work sequential whenever sequential code meets the **caller contract**. When launching concurrent work, trace a single job from admission to its last observable effect and name who can still act after the caller leaves.

## Core invariants

- **Explicit ownership**: name the owner of every blocking point, the event that unblocks it (preventing goroutine leaks), and the observation proving cleanup finished. Remember a caller can stop waiting while the job still holds capacity.
- **Admission & locks**: bound work before launch, recheck eligibility after waiting, and keep each state transition under one owner. Move slow work, I/O, callbacks, and notifications outside the lock while preserving the lock-guarded predicate. Maintain consistent lock ordering and ensure workers never require a lock held by the caller waiting on them to exit.
- **Happens-before publication**: prove cross-goroutine visibility with a [Go memory model happens-before edge](https://go.dev/ref/mem). Use a mutex for compound invariants unless profiling justifies a complete lock-free protocol.
- **Distinct stop states**: separate *stop requested*, *work stopped*, and *result accounted for*.

## Branch references

Open only the branch you are deciding:

| When deciding | Read |
| --- | --- |
| Goroutine shutdown, slot release, `WaitGroup`/`errgroup`, uninterruptible I/O, `context.AfterFunc`, package singletons, panic isolation | [references/execution.md](references/execution.md) |
| `select` tie-breaking, generation tokens/ABA, barriers, `synctest`, Go 1.23–1.27 timers | [references/admission.md](references/admission.md) |

## Done when

Tests (with `-race` and deterministic sync or `testing/synctest` via `go-testing`) exercise the last permitted admission, a canceled waiter, and the next caller after cleanup.
