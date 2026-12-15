# Scanner bytes across a handoff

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
