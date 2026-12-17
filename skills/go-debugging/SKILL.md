---
name: go-debugging
description: >-
  Diagnose a Go regression, flaky test, goroutine leak, stalled shutdown, wrong response, build mismatch, lost commit reply or mutation timeout.
license: MIT OR Apache-2.0
---

# Root-cause Go diagnostics

Where did the two runs first diverge? Reproduce on the smallest path that still has the failure. Compare the same command, inputs, seed, build tags, workspace, toolchain and service state on the base and candidate. Pick one observation that separates the leading explanations.

**A test timed out.** Did it start? Check named run events, build failures, CPU pressure and concurrent workers before inferring a deadlock. Replay the same scope with enough resources. A larger timeout alone settles nothing.

**Work stopped (goroutine leak or stall).** Compare goroutine dumps (`SIGQUIT` / `pprof/goroutine`) over time with an execution trace, pool statistics or a block/mutex profile. Who holds the slot? Who can release it? Follow the last completed send, close, transaction and wakeup. Distinguish a canceled request from a stopped worker, real I/O from virtual time, and a lost response from a failed write. Reconcile the durable outcome before retry.

**The wrong value arrived.** Follow the input through each representation and its last reader. Force buffer reuse in a controlled order. Check **slice aliasing** even when `-race` is quiet. Compare the first response write with the intended error path. Inspect wrapped errors only through sanitized diagnostics.

Discard a falsified hypothesis. Report the reproducer, earliest proven divergence and unresolved alternatives. If authorized to fix, use [Go changes](../go-coder/SKILL.md) at the decision owner, retain the product regression, replay the original failure and remove probes.
