# Can the caller build it without you?

Try `var q Quota`. Private fields rule out an arbitrary field assignment from another package. They leave the [zero value](https://go.dev/ref/spec#The_zero_value) available. Named integer types also admit conversions. A constructor alone proves little about the value at a protected operation.

An empty buffer can be ready for use. A missing grant must admit nothing. Here zero means no grant and the limit is inclusive.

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

If omission must be reported separately, preserve presence until the boundary can return that error. If zero means unlimited in a published format, changing it to refusal breaks clients. Resolve the wire meaning once before admitting work.

## Does the checked value reach the effect?

Use names at the call site for swappable roles, such as source and destination accounts. A small struct can make related settings legible. Keep ordinary pairs such as `value, ok` and stored booleans. Split a mode argument into operations when callers would otherwise need to look up what true does.

Validate relations together. Guard sign, width and overflow before conversion, multiplication, slice indexing or allocation. For a bounded unsigned total, establish `used <= limit` before checking `cost <= limit-used`. Carry that checked amount into the debit. Protect the check and update together if another writer can intervene.

Decode into fresh temporary state when a failed decode must preserve the previous value. Bound bytes and elements while reading. Apply the same rule to restored data. Distinguish omission, null, empty and malformed input where the contract does. Copy mutable configuration that can still change underneath a validated decision.

Keep one state per key when outcomes exclude one another. A named constant set leaves other numbers representable. Handle unknown input explicitly and test every owned transition. Sort keys only when order is promised. A map's iteration order supplies no wire guarantee.
