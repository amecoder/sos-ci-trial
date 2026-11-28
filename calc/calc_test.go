package calc

import (
	"errors"
	"testing"
)

func TestSum(t *testing.T) {
	t.Parallel()
	if got := Sum([]int{1, 2, 3}); got != 6 {
		t.Fatalf("Sum = %d, want 6", got)
	}
}

func TestMean(t *testing.T) {
	t.Parallel()
	got, err := Mean([]int{2, 4})
	if err != nil || got != 3 {
		t.Fatalf("Mean = %v, %v; want 3, nil", got, err)
	}
}

func TestMeanEmpty(t *testing.T) {
	t.Parallel()
	if _, err := Mean(nil); !errors.Is(err, ErrDivideByZero) {
		t.Fatalf("Mean(nil) err = %v, want ErrDivideByZero", err)
	}
}
