---
name: go-testing
description: >-
  Design or audit Go tests, examples, fuzz targets, race checks and mutation evidence. Detect empty or skipped go test runs, test cancellation and verify contracts across implementations.
license: MIT OR Apache-2.0
---

# Falsifiable Go tests & Mutation Mental Test

What would turn this test red? Apply the **Mutation Mental Test**: remove the guard, swap the order of two effects or stop copying a retained slice. Name the assertion that would fail. If uncertain, make that change in a disposable copy and watch the product test fail for the intended reason.

Use the narrowest layer that can see the difference. Derive the expected result independently. Keep the input and decisive event visible. A helper may set up transport, leaving the real response in view. Check what a second caller observes after refusal, partial success, panic cleanup or cancellation. Preserve assertions on money, bounds, isolation, authorization, redaction and rollback.

- Prefer external `package p_test` for a reusable public promise. Use same-package tests for private algorithms and unreachable limits. Verify a disputed compile-time obligation with a minimal client and a control that compiles. An example without an output directive supplies compilation evidence only.
- Exercise the optional method the real caller selects. In [io.Copy](../go-coder/references/copy-paths-example.md), a source's WriterTo masks the destination's ReaderFrom. To reach ReaderFrom, expose only Read on the source, e.g. `struct{ io.Reader }{src}`. Assert the promised effect, such as bytes accounted for.
- Exercise precedence through the mounted HTTP handler. Use loopback for disconnects, framing or real streaming. Use an isolated real database, pooler or broker for its behavior. Never drop shared streams or mock away the boundary being proved.
- Supply a time or seed directly to pure logic. Coordinate goroutines by events. On Go 1.25+, [synctest](https://pkg.go.dev/testing/synctest) can isolate in-memory waits and virtual time. Wait establishes quiescence inside its bubble. Join owned work before return. Real sockets need their own synchronization. Avoid sleeps as proof.
- Run the race detector on exercised concurrent paths where supported. Persist meaningful fuzz failures as regression inputs. Distinguish seed execution from a timed fuzz campaign.

For a filtered run, [check actual test events](references/runs.md). When verifying mutation evidence, [check the diff and report](../go-coder/references/mutation.md#diff-mutations) before interpreting a score. For scripts and test utilities follow [native validation](../go-engineering-craft/SKILL.md#build-and-verification-glue). Stop when each consequential distinction has evidence at the layer making the promise.
