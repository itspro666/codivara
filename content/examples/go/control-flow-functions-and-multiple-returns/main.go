package main

import (
    "errors"
    "fmt"
)

func subtotal(prices []int) (int, error) {
    if prices == nil {
        return 0, errors.New("prices must not be nil")
    }
    total := 0
    for _, price := range prices {
        if price < 0 {
            return 0, fmt.Errorf("negative price: %d", price)
        }
        total += price
    }
    return total, nil
}

func main() {
    total, err := subtotal([]int{12, 7, 5})
    if err != nil {
        fmt.Println("error:", err)
        return
    }
    switch {
    case total == 0:
        fmt.Println("empty total")
    case total > 20:
        fmt.Println("large total:", total)
    default:
        fmt.Println("total:", total)
    }
}
