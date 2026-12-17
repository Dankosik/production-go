# Error wrapping, matching & partial progress

What can the caller do with the error? Write the recovery branch first. A reader supplied by a caller may report an error the caller recognizes. A storage driver chosen inside the package may change. Wrapping with `%w` exposes the cause to `errors.Is` / `errors.As` (and `errors.AsType` on Go 1.26+); opaque translation with `%v` formats the cause without committing to its identity. Decide which promise you can keep.

[Wrapping and translating errors](errors-example-1.md)

Preserve cancellation or a distinct retry decision if the client relies on it. Keep private text out of every response and diagnostic. Add safe operation context once. Give a broken reference both safe endpoints and a location. Use a **typed error** for structured data a caller acts on, a **sentinel error** for a stable category. Keep metric labels independent of prose.

## Partial results & error precedence

A Reader may deliver bytes with an error. Dropping the prefix can lose a record. Count bytes successfully copied and preserve a non-EOF source error when the contract requires it.

[Reading bytes with an error](errors-example-2.md)

Use io.Copy when its failure order fits. Its generic path writes returned data first. If both read and write fail, the write failure explains where progress stopped. [WriterTo and ReaderFrom can take over](copy-paths-example.md). ReadFull drops a simultaneous error once the requested count is satisfied. Keep literal io.EOF where a streaming API requires it.

## Can the client resume at n?

When a failed send accepts nothing, a simple loop carries the entire recovery protocol. There is no need for a result struct or a generic traversal.

[Resuming after a rejected send](errors-example-3.md)

Change send to an io.Writer and that promise disappears. Part of the next row may already be visible. Counting complete rows still helps reporting, but retrying the suffix could duplicate bytes. Establish a byte offset, an idempotent destination or an explicit recovery procedure before promising resume.

A buffered writer's sticky error works when only final success matters. Check `Flush` and any meaningful `Close` failure. Preserve the primary error unless the contract exposes both; `errors.Join` changes what `errors.Is` and `errors.As` can match.

[Wrapping decisions](https://go.dev/blog/go1.13-errors) · [Error values](https://go.dev/blog/errors-are-values) · [Reader](https://pkg.go.dev/io#Reader) · [Copy failure order](https://github.com/golang/go/blob/go1.27.4/src/io/io_test.go#L135-L145)
