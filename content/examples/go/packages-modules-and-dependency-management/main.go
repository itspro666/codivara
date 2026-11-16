package main

import (
    "fmt"
    "example.com/codivara/billing/money"
)

func main() {
    amount := money.Amount{Cents: 1250}
    fmt.Println(amount.String())
}
