package greyhoundapi

import (
	"context"
	"encoding/json"
	"errors"
	"net/http"
	"net/http/httptest"
	"reflect"
	"strings"
	"testing"
	"time"
)

type reply struct {
	status int
	head   map[string]string
	body   string
}

func rig(t *testing.T, plan ...reply) (*Client, *[]*http.Request) {
	t.Helper()
	seen := &[]*http.Request{}
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		*seen = append(*seen, r)
		next := reply{200, nil, `{"meta":{},"data":[]}`}
		if len(plan) > 0 {
			next, plan = plan[0], plan[1:]
		}
		for k, v := range next.head {
			w.Header().Set(k, v)
		}
		w.WriteHeader(next.status)
		_, _ = w.Write([]byte(next.body))
	}))
	t.Cleanup(srv.Close)
	c := New("k")
	c.BaseURL = srv.URL + "/v1"
	return c, seen
}

func TestEveryMethodReachesItsOwnPath(t *testing.T) {
	c, seen := rig(t)
	v, paths := reflect.ValueOf(c), map[string]bool{}
	for i := 0; i < v.NumMethod(); i++ {
		m := v.Type().Method(i)
		if m.Name == "Do" || m.Name == "Paginate" || m.Name == "WithContext" {
			continue
		}
		var args []reflect.Value
		for j := 1; j < m.Type.NumIn(); j++ {
			if m.Type.In(j) == reflect.TypeOf([]Params{}) {
				continue
			} else if m.Type.In(j) == reflect.TypeOf(Params{}) {
				args = append(args, reflect.ValueOf(Params(nil)))
			} else {
				args = append(args, reflect.ValueOf(7))
			}
		}
		if out := v.Method(i).Call(args); !out[1].IsNil() {
			t.Fatal(m.Name, out[1])
		}
		paths[(*seen)[len(*seen)-1].URL.Path] = true
	}
	if len(*seen) != 80 || len(paths) != 80 {
		t.Fatalf("%d calls, %d paths, wanted 80 of each", len(*seen), len(paths))
	}
	if h := (*seen)[0].Header; h.Get("X-API-Key") != "k" || !strings.HasPrefix(h.Get("User-Agent"), "greyhoundapi-go/") {
		t.Fatal("key or user agent not sent")
	}
}

func TestFilters(t *testing.T) {
	c, seen := rig(t)
	_, _ = c.Races(Params{"ids": []int{1, 2}, "is_handicap": true, "region": nil, "grade": ""})
	if q := (*seen)[0].URL.RawQuery; q != "ids=1-2&is_handicap=true" {
		t.Fatal(q)
	}
	_, _ = c.LatestResults(Params{"since": time.Date(2026, 12, 24, 17, 0, 0, 0, time.FixedZone("", 7*3600))})
	if q := (*seen)[1].URL.Query().Get("since"); q != "2026-12-24T10:00:00Z" {
		t.Fatal(q)
	}
}

func TestPages(t *testing.T) {
	c, seen := rig(t, reply{200, nil, `{"meta":{"next_cursor":"b"},"data":[{"race_id":1},{"race_id":2}]}`}, reply{200, nil, `{"meta":{"next_cursor":null},"data":[{"race_id":3}]}`})
	var ids []int64
	err := Each(c, "/races", Params{"region": "GB"}, func(r Race) error { ids = append(ids, *r.RaceID); return nil })
	if err != nil || !reflect.DeepEqual(ids, []int64{1, 2, 3}) || (*seen)[1].URL.RawQuery != "cursor=b&region=GB" {
		t.Fatal(ids, err)
	}
	stop := errors.New("enough")
	c, _ = rig(t, reply{200, nil, `{"meta":{},"data":[1,2]}`})
	if err := c.Paginate("/races", nil, func(json.RawMessage) error { return stop }); err != stop {
		t.Fatal(err)
	}
}

func TestErrors(t *testing.T) {
	c, _ := rig(t, reply{404, map[string]string{"X-Request-Id": "req_1"}, `{"error":{"code":"not_found","message":"No such race"}}`})
	_, err := Decode[Race](c.Race(1))
	var e *Error
	if !errors.As(err, &e) || e.Status != 404 || e.Code != "not_found" || e.RequestID != "req_1" || e.Message != "No such race" {
		t.Fatal(err)
	}
}

func TestWaiting(t *testing.T) {
	limited := func(code, after string) reply {
		return reply{429, map[string]string{"Retry-After": after}, `{"error":{"code":"` + code + `"}}`}
	}
	c, seen := rig(t, limited("rate_limited", "0"), reply{502, nil, "<html>"})
	if _, err := c.Status(); err != nil || len(*seen) != 3 {
		t.Fatal(err, len(*seen))
	}
	for _, r := range []reply{limited("quota_exceeded", "0"), limited("rate_limited", "90")} {
		c, seen = rig(t, r)
		if _, err := c.Status(); err == nil || len(*seen) != 1 {
			t.Fatal(err, len(*seen))
		}
	}
	c, _ = rig(t, limited("rate_limited", "30"))
	ctx, cancel := context.WithTimeout(context.Background(), 50*time.Millisecond)
	defer cancel()
	began := time.Now()
	if _, err := c.WithContext(ctx).Status(); err == nil || time.Since(began) > 5*time.Second {
		t.Fatal("a cancelled context did not end the wait")
	}
}

func TestMeta(t *testing.T) {
	c, _ := rig(t, reply{200, map[string]string{"X-RateLimit-Limit": "120", "X-RateLimit-Remaining": "119"}, `{"meta":{"count":2,"window":"yesterday"},"data":[]}`})
	env, err := c.Races(nil)
	if err != nil || env.Meta.Count != 2 || string(env.Meta.Extra["window"]) != `"yesterday"` || len(env.Meta.Extra) != 1 || env.RateLimit.Remaining != 119 {
		t.Fatal(env, err)
	}
}
