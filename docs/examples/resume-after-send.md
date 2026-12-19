# Resuming after a rejected send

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
