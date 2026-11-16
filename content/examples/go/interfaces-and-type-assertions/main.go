package main

import "fmt"

type Notifier interface { Notify() string }
type Email struct { Address string }
func (e Email) Notify() string { return "email:" + e.Address }
type SMS struct { Number string }
func (s SMS) Notify() string { return "sms:" + s.Number }

func describe(n Notifier) {
    switch value := n.(type) {
    case Email:
        fmt.Println("email destination:", value.Address)
    case SMS:
        fmt.Println("sms destination:", value.Number)
    default:
        fmt.Printf("other notifier: %T\n", value)
    }
}

func main() {
    var n Notifier = Email{Address: "ops@example.test"}
    fmt.Println(n.Notify())
    email, ok := n.(Email)
    fmt.Printf("asserted=%t address=%s\n", ok, email.Address)
    describe(n)
}
