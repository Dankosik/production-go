# Wrapping and translating errors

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
