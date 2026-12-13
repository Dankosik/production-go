# What can the caller do with the error?

Write the recovery branch first. A reader supplied by a caller may report an error the caller recognizes. A storage driver chosen inside the package may change. Wrapping either one with `%w` gives clients access to it. Decide whether you can keep that promise.

```go
package catalog

import (
	"database/sql"
	"errors"
	"fmt"
	"io"
	"testing/iotest"
)

// ErrMissing means the catalog has no entry for the requested key.
var ErrMissing = errors.New("entry missing")

func readHeader(r io.Reader, dst []byte) (int, error) {
	n, err := io.ReadFull(r, dst)
	if err != nil {
		return n, fmt.Errorf("read header: %w", err)
	}
	return n, nil
}

func lookupError(err error) error {
	if errors.Is(err, sql.ErrNoRows) {
		return ErrMissing
	}
	return errors.New("catalog unavailable")
}

func Example() {
	stop := errors.New("source stopped")
	_, err := readHeader(iotest.ErrReader(stop), make([]byte, 1))
	fmt.Println(errors.Is(err, stop))
	err = lookupError(sql.ErrNoRows)
	fmt.Println(errors.Is(err, ErrMissing), errors.Is(err, sql.ErrNoRows))
	// Output:
	// true
	// true false
}
```

The translator here is called only on failure and offers one other remedy. Preserve cancellation or a distinct retry decision if the client relies on it. Using `%v` in place of `%w` still prints the cause. Keep private text out of every response and diagnostic. Add safe operation context once. Give a broken reference both safe endpoints and a location. Use a typed error for data a caller acts on, a sentinel for a stable category. Keep metric labels independent of prose.

## Which result survives?

A Reader may deliver bytes with an error. Dropping the prefix can lose a record. This operation counts bytes successfully copied and preserves a non-EOF source error.

```go
package transfer

import (
	"bytes"
	"errors"
	"fmt"
	"io"
)

type finalChunk struct{ err error }

func (r finalChunk) Read(p []byte) (int, error) {
	return copy(p, "abc"), r.err
}

func Example() {
	stop := errors.New("source stopped")
	var dst bytes.Buffer
	n, err := io.Copy(&dst, finalChunk{stop})
	fmt.Println(n, dst.String(), errors.Is(err, stop))
	// Output: 3 abc true
}
```

Use io.Copy when its failure order fits. Its generic path writes returned data first. If both read and write fail, the write failure explains where progress stopped. WriterTo and ReaderFrom can take over. ReadFull drops a simultaneous error once the requested count is satisfied. Keep literal io.EOF where a streaming API requires it.

## Can the client resume at n?

When a failed send accepts nothing, a simple loop carries the entire recovery protocol. There is no need for a result struct or a generic traversal.

```go
package delivery

import (
	"errors"
	"fmt"
)

// Deliver stops at the first failed send. A failed send must accept nothing.
// The caller can resume with items[n:].
func Deliver(items []string, send func(string) error) (n int, err error) {
	for i, item := range items {
		if err := send(item); err != nil {
			return i, err
		}
	}
	return len(items), nil
}

func ExampleDeliver() {
	items := []string{"a", "b", "c"}
	stop := errors.New("refused")
	n, err := Deliver(items, func(item string) error {
		if item == "b" {
			return stop
		}
		return nil
	})
	fmt.Println(n, err, items[n:])
	// Output: 1 refused [b c]
}
```

Change send to an io.Writer and that promise disappears. Part of the next row may already be visible. Counting complete rows still helps reporting, but retrying the suffix could duplicate bytes. Establish a byte offset, an idempotent destination or an explicit recovery procedure before promising resume.

A buffered writer's sticky error works when only final success matters. Check Flush and any meaningful Close failure. Preserve the primary error unless the contract exposes both. Joining changes what Is and As can find.

[Wrapping decisions](https://go.dev/blog/go1.13-errors) · [Error values](https://go.dev/blog/errors-are-values) · [Reader](https://pkg.go.dev/io#Reader) · [Copy failure order](https://github.com/golang/go/blob/go1.27.4/src/io/io_test.go#L135-L145)
