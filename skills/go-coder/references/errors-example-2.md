# Reading bytes with an error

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
