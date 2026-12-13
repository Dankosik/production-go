package cut_test

import (
	"testing"

	"example.org/cut"
)

func TestInside(t *testing.T) {
	if !cut.Allows(7) || cut.Allows(9) || !cut.Positive(1) {
		t.Fatal("inside or outside")
	}
}
