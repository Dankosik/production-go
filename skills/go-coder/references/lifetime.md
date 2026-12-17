# Slice aliasing, buffer lifetime & cleanup

When is the last read? The next `Scan` call sets the deadline for using the previous `Scanner.Bytes()` token. Passing a slice as an argument to a goroutine copies only the slice header; even an unbuffered channel send can complete before the receiver finishes reading the backing array.

[Scanner bytes across a handoff](lifetime-example.md)

A live producer needs a draining consumer and an exit if that consumer leaves. If the next `Scan` can overwrite a token still in use, snapshot it with `bytes.Clone` (or `Text()` for a retained string) before the handoff. Keep `Bytes()` when the last read precedes the next `Scan`. Verify retained contents after advancing — a race-free run can still return the wrong line.

## Backing-array retention & aliasing

A **3-index slice** (`b[:n:n]`) prevents `append` from overwriting a neighbor, yet leaves element writes visible. A shallow clone still shares nested slices, maps and pointers. Copy only the mutable part whose lifetime changes (`bytes.Clone`, `strings.Clone`). Return pooled storage after the last user, including queued writes. For SQL, `sql.RawBytes` expires on `Next`, `Scan` or `Close`; scanning into `*[]byte` gives the caller a copy.

Distinguish when an iteration ends, when a retained item can change and how much **backing-array memory** a short subslice keeps alive.

## Cleanup ownership & defer in loops

Arrange cleanup as soon as the API makes the caller responsible. Some calls [return a release function even on error](release-example.md). Others provide a usable handle only on success.

Avoid **`defer` in long loops** by extracting a per-item function so files and locks are released per iteration rather than held until return. A caller lending a writer generally keeps `Close`. The layer adding buffering owns `Flush`. State who closes a returned stream and what an early exit does. For work crossing a return, follow [execution lifetime](../../go-concurrency/references/execution.md).

[Scanner.Bytes](https://pkg.go.dev/bufio#Scanner.Bytes) · [Rows.Scan](https://pkg.go.dev/database/sql#Rows.Scan)
