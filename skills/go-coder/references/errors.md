# Error wrapping, matching & partial progress

Write the caller's recovery branch first to decide what the error must expose.

## Wrapping vs translation

- **Wrap with `%w`** when the caller legitimately matches the underlying cause (`errors.Is`, `errors.As`, or Go 1.26+ `errors.AsType`)—for example, a caller-supplied `io.Reader` error or `context.Canceled`. Place `%w` at the end (`"operation context: %w"`) so wrapped chains read outer-to-inner consistently.
- **Translate with `%v` (opaque)** when wrapping an internal storage or driver error you must stay free to swap without breaking callers.
- Use a **typed error** for structured data a caller branches on, and a **sentinel error** for a stable category. Add safe operation context once, keep private details out of errors/responses, and keep metric labels independent of error text.
- **Return errors from fallible APIs.** Reserve `panic` for `Must*` startup helpers and impossible internal invariants; functions returning `error` (including registration APIs fed by config) record or return errors rather than panicking or calling `MustParse*`.

## Partial results & error precedence

- **`io.Reader` may return `n > 0` with a non-nil error.** Process returned bytes before handling the error so records are not silently dropped; see [reading bytes with an error](errors-example-2.md).
- **`io.Copy` failure order.** Its generic loop writes returned bytes before reporting a read error; if both read and write fail, the write error takes precedence. Remember [WriterTo and ReaderFrom can take over](copy-paths-example.md). `io.ReadFull` drops a simultaneous error once the requested byte count is filled. Preserve literal `io.EOF` where streaming contracts require it.

## Resuming after partial failure

- Returning `(n int, err error)` supports resuming at `items[n:]` **only when a failed item accepts nothing** (atomic per-item send).
- Against a streaming `io.Writer`, a failed row may have already flushed a partial prefix; retrying from `n` can duplicate bytes. Promise resume only with a byte offset, an idempotent sink, or an explicit recovery protocol.
- **Sticky errors & cleanup errors.** Buffered writers work with sticky errors when only final completion matters. Always inspect `Flush` and meaningful `Close` errors. Preserve the primary error unless the contract exposes both; note that `errors.Join` changes what `errors.Is` and `errors.As` match.

[Go 1.13 errors](https://go.dev/blog/go1.13-errors) · [Errors are values](https://go.dev/blog/errors-are-values) · [Copy failure order](https://github.com/golang/go/blob/go1.27.4/src/io/io_test.go#L135-L145)
