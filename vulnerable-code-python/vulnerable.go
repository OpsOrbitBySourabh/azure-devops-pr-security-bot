// Intentionally vulnerable demo code (do not deploy)
// Examples: command injection, path traversal

package main

import (
  "fmt"
  "io/ioutil"
  "net/http"
  "os/exec"
)

func handler(w http.ResponseWriter, r *http.Request) {
  file := r.URL.Query().Get("file")

  // ❌ Path traversal (reads arbitrary file)
  data, _ := ioutil.ReadFile("/uploads/" + file)

  cmd := r.URL.Query().Get("cmd")
  // ❌ Command injection
  out, _ := exec.Command("sh", "-c", cmd).CombinedOutput()

  fmt.Fprintf(w, "file=\n%s\ncmd=\n%s\n", string(data), string(out))
}

func main() {
  http.HandleFunc("/", handler)
  http.ListenAndServe(":8080", nil)
}
