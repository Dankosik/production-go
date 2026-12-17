---
name: go-concurrency
description: >-
  Design or change Go goroutines, context cancellation, channels, timers, locks, singleflight, worker limits, draining and shutdown.
license: MIT OR Apache-2.0
---

# Concurrency, cancellation & goroutine ownership

Who can still make progress after return? For a goroutine, blocking call, stream or slot, read [execution lifetime](references/execution.md). For a `select`, deadline, shared claim or wakeup, read [admission and waiting](references/admission.md).

Follow a single job from acceptance to its last effect. If sequential code meets the contract, leave it sequential. Otherwise name the owner of each blocking point, the event that unblocks it (no **goroutine leaks**) and the observation proving cleanup finished. A caller can stop waiting while the job still occupies capacity.

Bound work before launch. Recheck eligibility after waiting. Keep a transition and its state under one owner. Move slow work, I/O, callbacks and notifications outside a lock when the protocol allows. Preserve the predicate under the lock. Avoid **lock-order inversion** and waiting for a worker that needs that same lock to exit. Waiting for an exclusive writer should rarely occupy a database connection.

Prove publication with a **[happens-before edge](https://go.dev/ref/mem)** in the Go memory model. An atomic counter alone cannot keep a map and a queue consistent. Go atomics are sequentially consistent; use a mutex for a compound invariant unless a measured reason and a complete protocol justify something else. Never copy a used lock (`go vet` `copylocks`).

Distinguish stop requested, work stopped and result accounted for. Test the last permitted admission, a canceled waiter and the next caller. A clean race run covers the schedules exercised.
