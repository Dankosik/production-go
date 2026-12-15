# When io.Copy bypasses Read

The meter promises to count bytes, but embedding `*strings.Reader` promotes its WriteTo. [io.Copy](https://pkg.go.dev/io#Copy) selects that method on the dynamic source even after assignment to io.Reader. A new wrapper exposing only Read isolates the difference.

```go
package meter

import (
	"fmt"
	"io"
	"strings"
)

type meter struct {
	*strings.Reader
	read int
}

func (m *meter) Read(p []byte) (int, error) {
	n, err := m.Reader.Read(p)
	m.read += n
	return n, err
}

func Example() {
	m := &meter{Reader: strings.NewReader("blue")}
	var src io.Reader = m
	n, err := io.Copy(io.Discard, src)
	fmt.Println(n, m.read, err)

	m = &meter{Reader: strings.NewReader("blue")}
	src = struct{ io.Reader }{m}
	n, err = io.Copy(io.Discard, src)
	fmt.Println(n, m.read, err)
	// Output:
	// 4 0 <nil>
	// 4 4 <nil>
}
```

Fix the meter so callers can use it directly. A named input field avoids accidental promotion. If WriteTo is already promised, implement it with the same accounting. For a wrapper that only adds Close, [io.NopCloser](https://pkg.go.dev/io#NopCloser) deliberately preserves WriteTo.
