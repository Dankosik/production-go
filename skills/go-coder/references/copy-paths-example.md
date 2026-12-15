# Same bytes, different io.Copy paths

[io.Copy](https://pkg.go.dev/io#Copy) tries the source's WriterTo before the destination's ReaderFrom. To isolate the destination, both calls expose only Read on the source. The second call also limits the destination to Write.

```go
package transfer

import (
	"bytes"
	"fmt"
	"io"
	"strings"
)

func Example() {
	for _, generic := range []bool{false, true} {
		src := struct{ io.Reader }{strings.NewReader("abc")}
		var dst bytes.Buffer
		var w io.Writer = &dst
		if generic {
			w = struct{ io.Writer }{w}
		}
		_, hasReadFrom := w.(io.ReaderFrom)
		n, err := io.Copy(w, src)
		fmt.Println(hasReadFrom, n, dst.String(), err)
	}
	// Output:
	// true 3 abc <nil>
	// false 3 abc <nil>
}
```

The method check explains the fixture. A product test should assert the promised result or side effect. For example, a successful copy alone can miss [a broken byte count](wrapper-example.md).
