// Package greyhoundapi is the official Go client for the GreyhoundAPI: greyhound
// racing data for Great Britain, Australia and Ireland.
//
//	gapi := greyhoundapi.New(os.Getenv("GREYHOUNDAPI_KEY"))
//	races, err := greyhoundapi.Decode[[]greyhoundapi.Race](
//		gapi.ResultsYesterday(greyhoundapi.Params{"region": "GB"}))
//
// Standard library only. Documentation: https://greyhoundapi.com/documentation
package greyhoundapi

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"reflect"
	"strconv"
	"strings"
	"time"
)

// Version of this client.
const Version = "2.0.0"

// DefaultBaseURL is the API's address.
const DefaultBaseURL = "https://api.greyhoundapi.com/v1"

// Params holds the filters of a request. Nil and empty values are left out, a
// slice is joined with dashes (ids), and a time.Time is sent as UTC.
type Params map[string]interface{}

// Meta is what comes beside the data. Extra holds the fields only some endpoints send.
type Meta struct {
	RequestID   string                     `json:"request_id"`
	DataAsOf    string                     `json:"data_as_of"`
	Count       int                        `json:"count"`
	NextCursor  *string                    `json:"next_cursor"`
	Page        *int                       `json:"page"`
	PerPage     *int                       `json:"per_page"`
	Total       *int                       `json:"total"`
	TotalCapped bool                       `json:"total_capped"`
	TotalPages  *int                       `json:"total_pages"`
	NextPage    *int                       `json:"next_page"`
	PrevPage    *int                       `json:"prev_page"`
	Extra       map[string]json.RawMessage `json:"-"`
}

// UnmarshalJSON keeps every field, known or not.
func (m *Meta) UnmarshalJSON(b []byte) error {
	type plain Meta
	if err := json.Unmarshal(b, (*plain)(m)); err != nil {
		return err
	}
	if err := json.Unmarshal(b, &m.Extra); err != nil {
		return err
	}
	t := reflect.TypeOf(*m)
	for i := 0; i < t.NumField(); i++ {
		delete(m.Extra, t.Field(i).Tag.Get("json"))
	}
	return nil
}

// RateLimit is the per-minute allowance, as this answer gave it. Limit is 0 when it did not.
type RateLimit struct {
	Limit     int
	Remaining int
	Reset     string
}

// Envelope is one answer. Decode turns Data into a type.
type Envelope struct {
	Meta      Meta            `json:"meta"`
	Data      json.RawMessage `json:"data"`
	RateLimit RateLimit       `json:"-"`
}

// Error is any answer that is not a success, or a request that never got one
// (Code "network_error", Status 0).
type Error struct {
	Status     int
	Code       string
	Message    string
	RequestID  string
	RetryAfter time.Duration // zero when the API did not say
	hasRetry   bool
}

func (e *Error) Error() string {
	if e.Code != "" {
		return fmt.Sprintf("greyhoundapi: %d %s: %s", e.Status, e.Code, e.Message)
	}
	return fmt.Sprintf("greyhoundapi: %d: %s", e.Status, e.Message)
}

// Client is safe for use by many goroutines. Use New to make one.
type Client struct {
	APIKey  string
	BaseURL string
	HTTP    *http.Client
	// MaxRetries is how many times to try again after a dropped connection, a 5xx
	// answer or the per-minute limit. A used-up quota is never retried.
	MaxRetries int
	// MaxWait is the longest pause before one retry.
	MaxWait time.Duration
	ctx     context.Context
}

// New returns a Client with sensible defaults. Change its fields before first use.
func New(apiKey string) *Client {
	return &Client{
		APIKey:     apiKey,
		BaseURL:    DefaultBaseURL,
		HTTP:       &http.Client{Timeout: 30 * time.Second},
		MaxRetries: 2,
		MaxWait:    time.Minute,
	}
}

// WithContext returns a copy of the client whose requests, and waits, end with ctx.
func (c *Client) WithContext(ctx context.Context) *Client {
	d := *c
	d.ctx = ctx
	return &d
}

// Decode turns an answer into a type. It takes a method's two results as they come:
//
//	dog, err := greyhoundapi.Decode[greyhoundapi.Dog](gapi.Dog(dogID))
func Decode[T any](env *Envelope, err error) (T, error) {
	var out T
	if err != nil {
		return out, err
	}
	err = json.Unmarshal(env.Data, &out)
	// An empty object can arrive as []: the field is left empty and the rest is kept.
	var mismatch *json.UnmarshalTypeError
	if errors.As(err, &mismatch) && mismatch.Value == "array" && mismatch.Field != "" {
		err = nil
	}
	return out, err
}

// Value reads a field that may be nil: it gives the zero value when the figure is not known.
//
//	greyhoundapi.Value(run.RunTimeS)
func Value[T any](p *T) T {
	if p == nil {
		var zero T
		return zero
	}
	return *p
}

func param(v interface{}) string {
	switch x := v.(type) {
	case time.Time:
		return x.UTC().Format("2006-01-02T15:04:05Z")
	case string:
		return x
	}
	r := reflect.ValueOf(v)
	if r.Kind() == reflect.Ptr {
		if r.IsNil() {
			return ""
		}
		return param(r.Elem().Interface())
	}
	if r.Kind() == reflect.Slice || r.Kind() == reflect.Array {
		s := make([]string, r.Len())
		for i := range s {
			s[i] = param(r.Index(i).Interface())
		}
		return strings.Join(s, "-")
	}
	return fmt.Sprint(v)
}

// Do calls any path, for something this version has no method for.
func (c *Client) Do(method, path string, params Params) (*Envelope, error) {
	u := strings.TrimRight(c.BaseURL, "/") + path
	q := url.Values{}
	for k, v := range params {
		if v == nil {
			continue
		}
		if s := param(v); s != "" {
			q.Set(k, s)
		}
	}
	if len(q) > 0 {
		u += "?" + q.Encode()
	}
	ctx := c.ctx
	if ctx == nil {
		ctx = context.Background()
	}
	for attempt := 0; ; attempt++ {
		env, err := c.once(ctx, method, u)
		if err == nil {
			return env, nil
		}
		wait, again := c.wait(err, attempt)
		if !again || ctx.Err() != nil {
			return nil, err
		}
		t := time.NewTimer(wait)
		select {
		case <-ctx.Done():
			t.Stop()
			return nil, err
		case <-t.C:
		}
	}
}

func (c *Client) wait(err error, attempt int) (time.Duration, bool) {
	var e *Error
	if !errors.As(err, &e) || attempt >= c.MaxRetries {
		return 0, false
	}
	var d time.Duration
	switch {
	case e.Status == http.StatusTooManyRequests:
		if e.Code == "quota_exceeded" {
			return 0, false
		}
		d = e.RetryAfter
		if !e.hasRetry {
			now := time.Now()
			d = now.Truncate(time.Minute).Add(time.Minute + 500*time.Millisecond).Sub(now)
		}
	case e.Code == "network_error" || e.Status >= 500:
		d = 500 * time.Millisecond << attempt
	default:
		return 0, false
	}
	return d, d <= c.MaxWait
}

func (c *Client) once(ctx context.Context, method, u string) (*Envelope, error) {
	req, err := http.NewRequestWithContext(ctx, method, u, nil)
	if err != nil {
		return nil, err
	}
	req.Header.Set("X-API-Key", c.APIKey)
	req.Header.Set("Accept", "application/json")
	req.Header.Set("User-Agent", "greyhoundapi-go/"+Version)
	h := c.HTTP
	if h == nil {
		h = http.DefaultClient
	}
	resp, err := h.Do(req)
	if err != nil {
		return nil, &Error{Code: "network_error", Message: err.Error()}
	}
	defer resp.Body.Close()
	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, &Error{Code: "network_error", Message: err.Error()}
	}
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		var b struct {
			Error struct {
				Code    string `json:"code"`
				Message string `json:"message"`
			} `json:"error"`
		}
		_ = json.Unmarshal(body, &b)
		e := &Error{Status: resp.StatusCode, Code: b.Error.Code, Message: b.Error.Message, RequestID: resp.Header.Get("X-Request-Id")}
		if e.Message == "" {
			e.Message = http.StatusText(resp.StatusCode)
		}
		if n, err := strconv.Atoi(resp.Header.Get("Retry-After")); err == nil {
			e.RetryAfter, e.hasRetry = time.Duration(n)*time.Second, true
		}
		return nil, e
	}
	var env Envelope
	if err := json.Unmarshal(body, &env); err != nil {
		return nil, &Error{Status: resp.StatusCode, Code: "bad_response", Message: "the answer was not JSON: " + err.Error()}
	}
	env.RateLimit.Limit, _ = strconv.Atoi(resp.Header.Get("X-RateLimit-Limit"))
	env.RateLimit.Remaining, _ = strconv.Atoi(resp.Header.Get("X-RateLimit-Remaining"))
	env.RateLimit.Reset = resp.Header.Get("X-RateLimit-Reset")
	return &env, nil
}

func esc(v interface{}) string { return url.PathEscape(fmt.Sprint(v)) }

// Each calls fn with every item of a list, fetching the next page only when it
// is needed. An error from fn stops it and is returned as it is.
//
//	err := greyhoundapi.Each(gapi, "/races", greyhoundapi.Params{"region": "GB"},
//		func(r greyhoundapi.Race) error { fmt.Println(greyhoundapi.Value(r.RaceID)); return nil })
func Each[T any](c *Client, path string, params Params, fn func(T) error) error {
	return c.Paginate(path, params, func(raw json.RawMessage) error {
		item, err := Decode[T](&Envelope{Data: raw}, nil)
		if err != nil {
			return err
		}
		return fn(item)
	})
}

// Paginate is Each for the raw JSON of every item.
func (c *Client) Paginate(path string, params Params, fn func(item json.RawMessage) error) error {
	p := Params{}
	for k, v := range params {
		p[k] = v
	}
	last := ""
	for {
		env, err := c.Do("GET", path, p)
		if err != nil {
			return err
		}
		var items []json.RawMessage
		if err := json.Unmarshal(env.Data, &items); err != nil {
			return errors.New("greyhoundapi: Paginate needs a list endpoint")
		}
		for _, it := range items {
			if err := fn(it); err != nil {
				return err
			}
		}
		if env.Meta.NextCursor == nil || *env.Meta.NextCursor == "" || *env.Meta.NextCursor == last {
			return nil
		}
		last = *env.Meta.NextCursor
		p["cursor"] = last
	}
}
