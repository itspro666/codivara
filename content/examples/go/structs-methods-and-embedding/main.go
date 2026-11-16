package main

import "fmt"

type Audit struct {
    CreatedBy string
}

func (a Audit) OwnerLabel() string { return "owner:" + a.CreatedBy }

type Order struct {
    Audit
    Total int
}

func (o *Order) ApplyDiscount(amount int) {
    if amount > 0 && amount <= o.Total {
        o.Total -= amount
    }
}

func main() {
    order := Order{Audit: Audit{CreatedBy: "system"}, Total: 50}
    order.ApplyDiscount(10)
    fmt.Printf("%s total=%d\n", order.OwnerLabel(), order.Total)
}
