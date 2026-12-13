package cut_test

import (
	"testing"

	"example.org/cut"
)

func TestEqual(t *testing.T) {
	if !cut.Allows(8) {
		t.Fatal("inclusive quota rejected")
	}
}
