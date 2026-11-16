package money

import "fmt"

type Amount struct { Cents int64 }

func (a Amount) String() string {
    return fmt.Sprintf("$%d.%02d", a.Cents/100, a.Cents%100)
}
