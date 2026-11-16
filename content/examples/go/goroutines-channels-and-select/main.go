package main

import (
    "fmt"
    "time"
)

func sum(values []int) <-chan int {
    result := make(chan int, 1)
    go func() {
        total := 0
        for _, value := range values { total += value }
        result <- total
        close(result)
    }()
    return result
}

func main() {
    result := sum([]int{2, 3, 5})
    select {
    case total := <-result:
        fmt.Println("sum:", total)
    case <-time.After(time.Second):
        fmt.Println("timed out")
    }
}
