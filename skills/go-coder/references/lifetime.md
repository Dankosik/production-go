# When is the last read?

The call to Scan sets the deadline for using the previous token. Passing a slice as an argument to a goroutine copies the slice header. Even an unbuffered send can complete before the receiver finishes reading the array.

Here one client consumes the token immediately. The other queues it for a later reader. The small scanner buffer makes reuse easy to exercise.

```go
package lines

import (
	"bufio"
	"bytes"
	"fmt"
	"strings"
)

func Example() {
	s := bufio.NewScanner(strings.NewReader("red\nink\n"))
	s.Buffer(make([]byte, 4), 16)
	queue := make(chan []byte, 2)
	for s.Scan() {
		fmt.Println(len(s.Bytes()))
		queue <- bytes.Clone(s.Bytes())
	}
	close(queue)
	if err := s.Err(); err != nil {
		fmt.Println(err)
		return
	}
	for line := range queue {
		fmt.Println(string(line))
	}
	// Output:
	// 3
	// 3
	// red
	// ink
}
```

The queue holds exactly the two records in this fixture. A live producer needs a draining consumer and an exit if that consumer leaves. Clone **before** handing off. Use Text if the consumer wants a string. If the reader finishes before the next Scan by contract, keep Bytes without a copy. Verify retained contents after advancing. A race-free run can still return the wrong line.

## What else shares the storage?

Slicing with `b[:n:n]` can prevent append from overwriting a neighbor. It leaves element writes visible. A shallow clone still shares nested slices, maps and pointers. Copy only the mutable part whose lifetime changes. Return pooled storage after the last user, including queued writes. For SQL, RawBytes expires on Next, Scan or Close. Scanning into `*[]byte` gives the caller a copy.

Keep cleanup beside successful acquisition. Use a per-item function when defer in a long loop would hold every file until the loop returns. A caller lending a writer generally keeps Close. The layer adding buffering owns Flush. State who closes a returned stream and what an early exit does. For work crossing a return, follow [execution lifetime](../../go-concurrency/references/execution.md).

[Scanner.Bytes](https://pkg.go.dev/bufio#Scanner.Bytes) · [Rows.Scan](https://pkg.go.dev/database/sql#Rows.Scan)
