package main

import (
    "errors"
    "fmt"
    "strconv"
)

var ErrInvalidQuantity = errors.New("invalid quantity")

func parseQuantity(raw string) (int, error) {
    n, err := strconv.Atoi(raw)
    if err != nil {
        return 0, fmt.Errorf("parse quantity %q: %w", raw, err)
    }
    if n < 0 {
        return 0, fmt.Errorf("%w: %d", ErrInvalidQuantity, n)
    }
    return n, nil
}

func recoverBoundary(fn func()) (err error) {
    defer func() {
        if value := recover(); value != nil {
            err = fmt.Errorf("recovered panic at process boundary: %v", value)
        }
    }()
    fn()
    return nil
}

func main() {
    quantity, err := parseQuantity("12")
    fmt.Printf("quantity=%d err=%v\n", quantity, err)
    _, err = parseQuantity("-1")
    fmt.Printf("invalid=%t\n", errors.Is(err, ErrInvalidQuantity))
    err = recoverBoundary(func() { panic("unexpected state") })
    fmt.Println("boundary:", err)
}
