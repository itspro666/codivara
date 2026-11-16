package billing

import "testing"

func TestAdd(t *testing.T) {
    tests := []struct { name string; a, b, want int }{
        {"positive", 2, 3, 5},
        {"zero", 0, 0, 0},
        {"negative", -2, 1, -1},
    }
    for _, test := range tests {
        t.Run(test.name, func(t *testing.T) {
            if got := Add(test.a, test.b); got != test.want {
                t.Fatalf("Add(%d,%d)=%d want %d", test.a, test.b, got, test.want)
            }
        })
    }
}

func BenchmarkAdd(b *testing.B) {
    for i := 0; i < b.N; i++ { _ = Add(i, i+1) }
}
