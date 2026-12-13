package rejected

import (
	"context"
	"fmt"
	"sync"
)

func setup() {
	_, _ = context.WithCancel(context.Background()) // want lostcancel
	fmt.Printf("%d", "invalid")                     // want printf
}

func change(mu sync.Mutex) { // want copylocks
	mu.Lock()
	mu.Unlock()
}

func launch(group *sync.WaitGroup) {
	go func() {
		group.Add(1) // want waitgroup
		defer group.Done()
	}()
}
