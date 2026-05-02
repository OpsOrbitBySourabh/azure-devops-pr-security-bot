package main

import "fmt"

var password = "admin123"

func main() {
    input := "1 OR 1=1"
    query := "SELECT * FROM users WHERE id=" + input
    fmt.Println(query)
}