package main

import (
    "fmt"
    "unicode/utf8"
)

func main() {
    fixed := [3]int{12, 7, 5}
    copied := fixed
    copied[0] = 99

    values := []int{12, 7, 5}
    view := values[:2]
    view[0] = 99

    counts := map[string]int{"go": 2}
    count, ok := counts["rust"]

    word := "café"
    fmt.Printf("array=%v copied=%v\n", fixed, copied)
    fmt.Printf("slice=%v view=%v\n", values, view)
    fmt.Printf("map=%d present=%t\n", count, ok)
    fmt.Printf("string_bytes=%d runes=%d valid=%t\n", len(word), utf8.RuneCountInString(word), utf8.ValidString(word))
}
