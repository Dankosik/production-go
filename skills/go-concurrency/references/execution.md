# Who releases the last slot?

If the slot bounds running computations, release it when the worker stops. If it also bounds staged results, hand it to the publisher with the result. A rejected handoff leaves cleanup with the sender. If two halves can each finish last, join both before release.

## What does Stop promise?

Cancel tells the worker to stop. A wait lets the caller reuse the resource. Here one worker owns a slot, and the caller is entitled to take it again on return from stop.

```go
package worker

import (
	"context"
	"fmt"
)

func start(slots chan struct{}) func() {
	slots <- struct{}{}
	ctx, cancel := context.WithCancel(context.Background())
	done := make(chan struct{})
	go func() {
		defer close(done)
		defer func() { <-slots }()
		<-ctx.Done()
	}()
	return func() {
		cancel()
		<-done
	}
}

func Example() {
	slots := make(chan struct{}, 1)
	stop := start(slots)
	fmt.Println(len(slots))
	stop()
	fmt.Println(len(slots))
	// Output:
	// 1
	// 0
}
```

This example assumes admission can wait and models an idle worker. Defers run in reverse order. The release happens before the close observed by stop. A read stuck in an arbitrary io.Reader will never reach the select just because the context was canceled. Use a supported deadline, an owned close that unblocks the operation, or explicit bounded supervision. Avoid launching a goroutine per timeout around an uninterruptible call, and prefer a synchronous lifecycle hook over a per-call `context.AfterFunc` goroutine on hot request or RPC paths.

Register work before waiting can observe an empty group. With WaitGroup.Add, add before launch and defer Done in the worker. [WaitGroup.Go](https://pkg.go.dev/sync#WaitGroup.Go) requires Go 1.25 and a function that cannot panic. An existing [errgroup](https://pkg.go.dev/golang.org/x/sync/errgroup) can pair failure with cancellation. Its limit may block Go itself. Wait for everyone and keep the reported failure policy explicit.

Stop new producers before closing their output. Join senders, flush or discard accepted work according to contract, account for completed results even during forced shutdown and release the pool last. Pass initialized clients explicitly rather than caching fallible constructors in package-global `sync.OnceValues` (a single transient failure sticks for the process lifetime). An unhandled panic in a goroutine affects the process. If isolation is required, recover at that goroutine's boundary, restore invariants and report its actual outcome.

[Cancellation](https://pkg.go.dev/context#CancelFunc) · [Synchronization](https://go.dev/ref/mem)
