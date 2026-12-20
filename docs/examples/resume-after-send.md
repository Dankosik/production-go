# Resuming after a rejected send

The first unaccepted item is the resume point. With one atomic send per item, the index of the failed call already tells us how many items succeeded.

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

## When does a counter earn its place?

This version keeps a separate count. Both implementations pass the same retry scenario. For this contract I prefer the index above because the reader can see the retry boundary at the failing call. Counting separately makes sense if the result measures something else, such as bytes accepted across different-sized items.

```go
package delivery

import (
	"errors"
	"fmt"
)

func Deliver(items []string, send func(string) error) (int, error) {
	accepted := 0
	for _, item := range items {
		if err := send(item); err != nil {
			return accepted, err
		}
		accepted++
	}
	return accepted, nil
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
