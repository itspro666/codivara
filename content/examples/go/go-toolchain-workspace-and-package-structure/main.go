package main

import (
    "fmt"
    "runtime"
)

func main() {
    fmt.Printf("toolchain=%s\n", runtime.Version())
    fmt.Printf("target=%s/%s\n", runtime.GOOS, runtime.GOARCH)
}
