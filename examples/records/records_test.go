package records_test

import (
	"errors"
	"io"
	"strings"
	"testing"
	"testing/iotest"

	"example.org/records"
)

func TestSingle(t *testing.T) {
	got, err := records.Read(strings.NewReader("one\n"))
	if err != nil || len(got) != 1 || string(got[0]) != "one" {
		t.Fatal(got, err)
	}
}

func TestReadReturnsPrefixAndSourceError(t *testing.T) {
	stop := errors.New("input stopped")
	r := io.MultiReader(strings.NewReader("first-01\nother-02\n"), iotest.ErrReader(stop))
	got, err := records.Read(r)
	if !errors.Is(err, stop) {
		t.Fatalf("Read error = %v, want source error", err)
	}
	if len(got) != 2 || string(got[0]) != "first-01" || string(got[1]) != "other-02" {
		t.Fatalf("Read returned %q before the error", got)
	}
}
