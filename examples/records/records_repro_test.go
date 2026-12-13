package records_test

import (
	"strings"
	"testing"

	"example.org/records"
)

func TestReadTwoLinesWithinBuffer(t *testing.T) {
	got, err := records.Read(strings.NewReader("first-1\nother-2\n"))
	if err != nil || len(got) != 2 || string(got[0]) != "first-1" || string(got[1]) != "other-2" {
		t.Fatal("want first-1 then other-2, got", got, err)
	}
}

func TestReadKeepsFirstLineAcrossRefill(t *testing.T) {
	// Each line occupies nine bytes including its newline. Both cannot fit in 16 bytes.
	got, err := records.Read(strings.NewReader("first-01\nother-02\n"))
	if err != nil || len(got) != 2 || len(got[0]) == 0 || len(got[1]) == 0 {
		t.Fatal("want two nonempty records, got", got, err)
	}
	if string(got[0]) != "first-01" || string(got[1]) != "other-02" {
		t.Fatal("want first-01 then other-02, got", string(got[0]), string(got[1]),
			"same first byte address", &got[0][0] == &got[1][0])
	}
}
