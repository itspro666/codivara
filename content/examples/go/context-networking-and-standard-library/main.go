package main

import (
    "context"
    "fmt"
    "io"
    "net"
    "time"
)

func main() {
    ctx, cancel := context.WithTimeout(context.Background(), time.Second)
    defer cancel()

    left, right := net.Pipe()
    defer left.Close()
    defer right.Close()
    go func() {
        defer right.Close()
        _, _ = right.Write([]byte("request"))
    }()
    payload := make([]byte, len("request"))
    if _, err := io.ReadFull(left, payload); err != nil {
        panic(err)
    }
    host, port, err := net.SplitHostPort("127.0.0.1:8080")
    if err != nil { panic(err) }
    select {
    case <-ctx.Done():
        fmt.Println("context:", ctx.Err())
    default:
        fmt.Printf("payload=%s endpoint=%s:%s\n", payload, host, port)
    }
}
