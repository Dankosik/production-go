---
name: go-concurrency
description: >-
  Design or change Go goroutines, context cancellation, channels, timers, locks, singleflight, worker limits, draining and shutdown.
license: MIT OR Apache-2.0
---

# Who can still make progress after return?

For a goroutine, blocking call, stream or slot, read [execution lifetime](references/execution.md). For a select, deadline, shared claim or wakeup, read [admission and waiting](references/admission.md).

Follow a single job from acceptance to its last effect. If sequential code meets the contract, leave it sequential. Otherwise name the owner of each block, the event that unblocks it and the observation proving cleanup finished. A caller can stop waiting while the job still occupies capacity.

Bound work before launch. Recheck eligibility after waiting. Keep a transition and its state under one owner. Move slow work, callbacks and notifications outside a lock when the protocol allows. Preserve the predicate under the lock. Avoid waiting for a worker that needs that same lock to exit. Waiting for an exclusive writer should rarely occupy a database connection.

Prove publication with a [synchronization edge](https://go.dev/ref/mem). An atomic counter alone cannot keep a map and a queue consistent. Go atomics are sequentially consistent. Use a mutex for a compound invariant unless a measured reason and a complete protocol justify something else. Never copy a used lock.

Distinguish stop requested, work stopped and result accounted for. Test the last permitted admission, a canceled waiter and the next caller. A clean race run covers the schedules exercised.
