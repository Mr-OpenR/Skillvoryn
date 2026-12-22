package main

import (
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

func TestEndpoint(t *testing.T) {
	for _, u := range []string{"http://example.org/v1", "https://a:b@host", "file:///x", ""} {
		if endpoint(u) {
			t.Fatal(u)
		}
	}
	for _, u := range []string{"http://127.0.0.1:1234/v1", "https://example.org/v1"} {
		if !endpoint(u) {
			t.Fatal(u)
		}
	}
}
func TestProxy(t *testing.T) {
	backend := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path != "/v1/chat/completions" || r.Header.Get("Authorization") != "Bearer fake" {
			t.Error("wrong upstream request")
		}
		w.Write([]byte("{}"))
	}))
	defer backend.Close()
	t.Setenv("SKILLVORYN_API", backend.URL+"/v1")
	t.Setenv("SKILLVORYN_KEY", "fake")
	h := handler("localhost")
	for _, origin := range []string{"https://example.org", "http://localhost"} {
		r := httptest.NewRequest("POST", "http://localhost/chat/completions", strings.NewReader("{}"))
		r.Header.Set("Origin", origin)
		r.Header.Set("Content-Type", "application/json")
		w := httptest.NewRecorder()
		h.ServeHTTP(w, r)
		if origin == "http://localhost" && w.Code != 200 || origin != "http://localhost" && w.Code != 403 {
			t.Fatal(w.Code)
		}
	}
}
