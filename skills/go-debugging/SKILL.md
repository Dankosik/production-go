---
name: go-debugging
description: >-
  Gated Go root-cause diagnosis loop. Use when debugging Go regressions, flakes,
  goroutine leaks, timeouts, wrong values, or ambiguous commits.
license: MIT OR Apache-2.0
---

# Root-cause Go diagnostics

Read the repo's `GLOSSARY.md` and relevant ADRs if present. Skip a phase only when explicitly justified. Redact secrets (`<REDACTED>`) in every shown command, log, or artifact.

## Phase 1: Build a tight red loop (hard gate)

Produce **one command** you have already run that goes **red** on the exact user symptom, matching build tags, Go toolchain, seed, workspace, and service state.
- For filtered `go test` commands, call the Skill tool with `go-testing` to confirm **verified test events** (a passing exit code can hide zero executed tests).
- For flakes or races, raise the reproduction rate first (`-count=100`, `-race`, parallelism, narrower timing windows) until it fails reliably.
- If you cannot construct a red loop, stop, list what you tried, and ask the user for access, a redacted artifact, or permission to add temporary instrumentation.

**Done when:** one fast, repeatable command is already red on the exact symptom. **No red command, no Phase 2**—stop if you catch yourself theorizing from source before reproducing.

## Phase 2: Minimise

Shrink inputs, concurrency, config, and call path one cut at a time, re-running the loop after each cut.

**Done when:** every remaining element is load-bearing—removing any single piece turns the loop green.

## Phase 3: Hypothesise

Write **3–5 ranked falsifiable hypotheses** before editing or instrumenting:
- Format: *"If `<X>` is the cause, changing `<Y>` will `<observable outcome>`."* Discard any hypothesis without a concrete prediction.
- Show the ranked list to the user when interactive (proceed if unattended).

## Phase 4: Probe (by symptom branch)

Map each probe to one hypothesis and change one variable at a time. Tag temporary debug logs `[DEBUG-<id>]`.

- **Timeout**: check `go test -json` run events, build failures, CPU pressure, and concurrent worker load before inferring deadlock; a larger timeout settles nothing.
- **Goroutine leak or stall**: compare `SIGQUIT` or `pprof/goroutine` dumps over time with `go tool trace`, pool stats, and block/mutex profiles. Identify who holds the slot, who can release it, and the last completed send, close, transaction, or wakeup. Separate canceled requests from stopped workers, virtual time from real I/O, and ambiguous commits from confirmed aborts (reconcile durable state before retrying).
- **Wrong value**: trace input across each representation to its last reader; force buffer reuse in deterministic order; inspect **slice aliasing** even when `-race` is quiet; compare the first response write against the intended error path; inspect wrapped errors only through redacted diagnostics.

Discard falsified hypotheses immediately.

## Phase 5: Fix & lock down

If authorized to modify code, call the Skill tool with `go-coder` to fix the **owner**. Turn the minimised reproducer into a failing regression test before applying the fix, apply the fix, and re-run both the regression test and the original Phase 1 loop.

## Phase 6: Cleanup (done when all checked)

- [ ] Original Phase 1 loop is green
- [ ] Regression test passes with **verified test events**
- [ ] Zero `[DEBUG-...]` instrumentation or throwaway harnesses remain
- [ ] Report states the reproducer, earliest proven divergence, winning hypothesis, and any unresolved alternatives
