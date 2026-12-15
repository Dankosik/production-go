# When is the last read?

The call to Scan sets the deadline for using the previous token. Passing a slice as an argument to a goroutine copies the slice header. Even an unbuffered send can complete before the receiver finishes reading the array.

[Scanner bytes across a handoff](lifetime-example.md)

A live producer needs a draining consumer and an exit if that consumer leaves. If the next Scan can overwrite a token still in use, copy it before the handoff. Keep Bytes when the last read precedes the next Scan. Use Text for a retained string. Verify retained contents after advancing. A race-free run can still return the wrong line.

## What else shares the storage?

Slicing with `b[:n:n]` can prevent append from overwriting a neighbor. It leaves element writes visible. A shallow clone still shares nested slices, maps and pointers. Copy only the mutable part whose lifetime changes. Return pooled storage after the last user, including queued writes. For SQL, RawBytes expires on Next, Scan or Close. Scanning into `*[]byte` gives the caller a copy.

Distinguish when an iteration ends, when a retained item can change and how much storage that item keeps alive. A short subslice can keep the whole input array reachable.

## When does the caller owe cleanup?

Arrange cleanup as soon as the API makes the caller responsible. Some calls [return a release function even on error](release-example.md). Others provide a usable handle only on success.

Use a per-item function when defer in a long loop would hold every file until the loop returns. A caller lending a writer generally keeps Close. The layer adding buffering owns Flush. State who closes a returned stream and what an early exit does. For work crossing a return, follow [execution lifetime](../../go-concurrency/references/execution.md).

[Scanner.Bytes](https://pkg.go.dev/bufio#Scanner.Bytes) · [Rows.Scan](https://pkg.go.dev/database/sql#Rows.Scan)
