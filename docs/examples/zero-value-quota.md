# Inclusive quota with a closed zero value

```go
package quota

import "fmt"

// Grant limits the number of seats in one request. Its zero value denies all.
type Grant struct{ seats uint }

// New grants up to seats per request. Zero disables admission.
func New(seats uint) Grant { return Grant{seats: seats} }

// Allows reports whether a nonempty request fits in g.
func (g Grant) Allows(n uint) bool {
	return n > 0 && n <= g.seats
}

func ExampleGrant_Allows() {
	var absent Grant
	fmt.Println(absent.Allows(0), absent.Allows(1))
	fmt.Println(New(8).Allows(8), New(8).Allows(9))
	// Output:
	// false false
	// true false
}
```
