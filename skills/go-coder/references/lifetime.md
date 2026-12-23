# Slice aliasing, buffer lifetime & cleanup

## Buffer reuse & handoffs

Borrow for immediate inspection. Copy caller-owned mutable data before retaining a decision that must survive later writes, including the nested layers the caller can still change. If the contract transfers ownership, state when the handoff takes effect and who can reuse the data on rejection. Preserve a clear API when saving a small copy would make callers coordinate lifetimes.

Identify the last read of every slice. Passing a slice to a goroutine or channel copies only the header—even an unbuffered channel send can return before the receiver finishes reading the backing array.

- **`bufio.Scanner.Bytes()`** expires on the next `Scan` call; see [scanner bytes across a handoff](lifetime-example.md). Snapshot with `bytes.Clone` (or `Text()`) whenever a value outlives the current iteration; keep zero-copy `Bytes()` only when the last read finishes before the next `Scan`.
- **`sql.RawBytes`** expires on `Next`, `Scan`, or `Close`; scan into `*[]byte` when callers retain the value.
- Verify retained values **after advancing and refilling the buffer**—`-race` stays quiet on sequential aliasing bugs.

## Backing-array retention & aliasing

- A **3-index slice** (`b[:n:n]`) stops `append` from clobbering neighbors, yet element writes remain aliased and the full backing array stays pinned in memory.
- A shallow clone still shares nested slices, maps and pointers.
- Return pooled buffers only after the last consumer—including queued writes—finishes.

## Cleanup ownership

- Install cleanup as soon as the API transfers ownership. Some APIs [return a release function even on error](release-example.md); others return a valid handle only on success.
- **Order `defer` for LIFO teardown.** Register `defer resource.Close()` immediately after creating the resource, and register consumers or observers (metrics callbacks, servers, workers) afterward so LIFO stops them before the resource closes.
- **Bound detached cleanup contexts and check `Deadline()`.** Check `ok` from `ctx.Deadline()` before subtracting a reserve (without a deadline it returns zero `time.Time{}`). `context.WithoutCancel` strips both cancellation and deadline—wrap it in an explicit `context.WithTimeout` aligned with the outer shutdown budget, and tag shutdown or serve timeout errors distinctly so callers do not misclassify them as startup timeouts.
- A caller lending an `io.Writer` owns `Close`; the layer adding buffering owns `Flush`. Document who closes a returned stream and what early exit does.
- For work that outlives the function return, call the Skill tool with `go-concurrency`.

[Scanner.Bytes](https://pkg.go.dev/bufio#Scanner.Bytes) · [Rows.Scan](https://pkg.go.dev/database/sql#Rows.Scan)
