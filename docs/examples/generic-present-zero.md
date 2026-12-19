# Preserving a type and a present zero

```go
package batch

import "fmt"

func last[T any](items []T) (T, bool) {
	if len(items) == 0 {
		var zero T
		return zero, false
	}
	return items[len(items)-1], true
}

func Example() {
	n, found := last([]int{5, 0})
	fmt.Println(n, found)
	word, found := last([]string{})
	fmt.Printf("%q %t\n", word, found)
	// Output:
	// 0 true
	// "" false
}
```
