// Package calc provides tiny arithmetic helpers.
package calc

import "errors"

// ErrDivideByZero is returned when dividing by zero.
var ErrDivideByZero = errors.New("division by zero")

// Sum returns the sum of values.
func Sum(values []int) int {
	total := 0
	for _, v := range values {
		total += v
	}
	return total
}

// Mean returns the average of values.
func Mean(values []int) (float64, error) {
	if len(values) == 0 {
		return 0, ErrDivideByZero
	}
	return float64(Sum(values)) / float64(len(values)), nil
}
