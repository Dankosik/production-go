# Substantive Go change workflow

Use this sequence for substantive single-workspace Go changes (Tier 2). Record the goal, base SHA, starting HEAD, and scope before editing, and preserve unrelated workspace changes. For high-stakes irreversible seams requiring head-to-head isolated clones, tell the user to run `/go-deliver`.

## 1. Lock the caller contract (when costly to reverse)

When introducing or changing a public API, schema, or wire format that callers will depend on:
- Call the Skill tool with `go-engineering-craft` to validate seam placement, caller obligations, and whether `Design It Twice` applies.
- Define the exported surface, zero-value semantics, error contract, and 3–5 falsifiable invariants before writing implementation logic.

## 2. Build in vertical red-green slices

- Before writing a new validator, outbound client, CLI harness, or telemetry helper, search sibling packages first—reuse or extract one owner instead of duplicating a mechanism that can drift.
- Call the Skill tool with `go-testing` to agree on the **seams** under test and drive vertical **red → green** slices (one failing test, then minimal passing code).
- Call each specialist skill matching the seams touched (`go-concurrency`, `go-http-api`, `go-postgres`, `go-security`, `go-performance`, `go-dependencies`).

## 3. Pass the green gate

Run the project's native validation commands (for standalone modules: `gofmt -l .` with empty output on owned Go files, `go vet ./...`, and uncached `go test -count=1 -race -json ./...`).
- Confirm **verified test events** (`go-testing`): every expected package, test, and subtest executed and passed with zero hidden skips.
- For modified security, concurrency, lifetime, or persistence guards, prove test sensitivity with the `Mutation Mental Test`—and run `gremlins` or a disposable manual mutation when uncertainty remains (`go-testing`).

## 4. Read back as the next maintainer

Once green, hold behavior fixed. In the same session, start from a real caller and read through each effect and failure using only what the code and its contract tell you.

- What might the caller reasonably misunderstand about ownership, partial progress or safe retry?
- Where must a reader combine branches or reconstruct a relationship to see one domain rule? Which edits would have to land together if that rule changed?
- Which layer could disappear without making the caller responsible for another decision, ordering constraint or cleanup step?

Revise only where the answer reveals a concrete improvement. Preserve compatibility, error precedence, partial progress, aliasing and cleanup order. Recheck any edits before review. Self-review in the same session catches local clarity issues but systematically misses own blind spots—use Step 5 rather than treating read-back as independent review.

## 5. Independent review

Trigger independent review on request, under repo policy, or whenever modifying trust, concurrency, persistence, or irreversible public-contract seams:
- Call the Skill tool with `go-review` in a **fresh read-only context window** (do not fork parent conversation history).
- Follow `go-review`'s refutation rule for every finding: reproduce confirmed defects in **red** before fixing, keep the regression test, and re-run affected checks.

## Done when

- Every modified **caller contract** has passing **verified test events** on the final tree (re-run checks after every edit; never reuse receipts across changed inputs).
- Every modified critical guard is covered by a test that fails when the guard is inverted or removed.
- Triggered `go-review` returns `PASS`, and any unavailable environment check (for example, race detector or live database) is stated explicitly as pending.
- No publishing or pushing authority is assumed.
