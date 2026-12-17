# Can two events win together?

A [select](https://go.dev/ref/spec#Select_statements) evaluates send values before choosing. Avoid charging a quota or consuming an input in a send expression. When send and cancellation are both ready, either may win. A pre-check can observe cancellation that already happened. It cannot establish a strict cutoff.

If one last handoff is allowed, select between sending a prepared value and cancellation. Return the unsent value on refusal. Once sent, wait for an acknowledgment if processing matters. A canceled wait says nothing about the receiver's effect. If closure forbids any later admission, serialize seal and claim in the same owner. Check shutdown, epoch, capacity and deadline at that decision. Never hold the state lock across a blocking send.

## Generation tokens, ABA & barriers

Install cleanup as part of publishing a claim. A departing follower should relinquish only its own wait. On leader failure remove only the matching **generation token (epoch)** to prevent ABA deletion of a replacement owner. Publish a terminal state or arrange a retry for everyone already waiting. Decide a result under the lock, then notify through the captured channel after unlocking when safe. A lock-protected predicate with `Cond.Wait` needs a loop. Test a replacement owner arriving before late cleanup.

Snapshot a barrier's participant set so later arrivals cannot livelock it. Bound drains of ready events. Retain the original deadline across retries and reset idle time only on qualifying progress. Check duration arithmetic and the equality case. A ticker may drop ticks.

## Did the sender actually leave?

Here no consumer ever arrives. Wait lets the sender block. A premature return is visible before cancellation. Removing the cancellation case leaves a blocked sender and fails the test.

```go
package handoff

import (
	"context"
	"testing"
	"testing/synctest"
)

func offer(ctx context.Context, out chan<- string, value string) error {
	select {
	case out <- value:
		return nil
	case <-ctx.Done():
		return ctx.Err()
	}
}

func TestAbandonedReceiver(t *testing.T) {
	synctest.Test(t, func(t *testing.T) {
		ctx, cancel := context.WithCancel(t.Context())
		defer cancel()
		out := make(chan string)
		done := make(chan error, 1)
		go func() { done <- offer(ctx, out, "job") }()
		synctest.Wait()
		select {
		case err := <-done:
			t.Fatalf("offer ended before cancellation: %v", err)
		default:
		}
		cancel()
		if err := <-done; err != context.Canceled {
			t.Fatalf("offer returned %v", err)
		}
	})
}
```

The buffered result channel lets the worker report without waiting for the test. [synctest.Test](https://pkg.go.dev/testing/synctest#Test) waits for the whole bubble to exit. This case proves nothing about the tie when a receiver is ready too.

[Go 1.23](https://go.dev/doc/go1.23) changed channel timers. On 1.23 through 1.26 check the main module and effective asynctimerchan setting. [Go 1.27](https://go.dev/doc/go1.27) removed that switch. An unconditional drain after Stop can block. Use the protocol for the actual runtime. AfterFunc callbacks need separate coordination.
