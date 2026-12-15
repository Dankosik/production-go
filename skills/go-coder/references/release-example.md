# A failed snapshot can still hold a lease

The client must discard a partial result and return the storage. The [Prometheus transactional gatherer](https://github.com/prometheus/client_golang/blob/8a42da3e4bfdc7ea408fcd886064dffc4daffb22/prometheus/registry.go#L1056-L1061) has this release obligation. Here a small example makes the two effects visible.

```go
package snapshot

import (
	"errors"
	"fmt"
)

// Acquire always returns a release function, including on partial failure.
type Acquire func() (items []string, release func(), err error)

func publish(acquire Acquire) error {
	items, release, err := acquire()
	defer release()
	if err != nil {
		return err
	}
	fmt.Println("published", items)
	return nil
}

func Example() {
	failed := errors.New("partial")
	releases := 0
	acquire := func() ([]string, func(), error) {
		return []string{"a"}, func() { releases++ }, failed
	}
	err := publish(acquire)
	fmt.Println(errors.Is(err, failed), releases)
	// Output: true 1
}
```

Moving defer past the error check leaks this lease. For an API that grants a lease only on success, install cleanup after the success check.
