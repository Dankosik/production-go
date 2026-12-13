package records

import (
	"bufio"
	"bytes"
	"io"
)

// Read returns independent copies of the lines emitted by bufio.ScanLines.
// A scanning error leaves those lines usable. The caller owns r.
func Read(r io.Reader) ([][]byte, error) {
	scan := bufio.NewScanner(r)
	scan.Buffer(make([]byte, 16), 1<<20)
	var batch [][]byte
	for scan.Scan() {
		batch = append(batch, bytes.Clone(scan.Bytes()))
	}
	return batch, scan.Err()
}
