package main

import "fmt"

type Account struct {
    ID int
    Name string
    Active bool
}

func main() {
    var count int
    var label string
    var active bool
    var items []string
    var balances map[string]int
    var account Account
    inferred := 42
    fmt.Printf("zero=%d,%q,%t,%v,%v,%+v\n", count, label, active, items, balances, account)
    fmt.Printf("inferred=%T:%v\n", inferred, inferred)
}
