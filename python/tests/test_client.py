"""Run with: python -m unittest discover -s tests   (no key and no network needed)"""
import datetime
import inspect
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

from greyhoundapi import GreyhoundAPI, GreyhoundAPIError

SEEN = []
PLAN = []


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        SEEN.append((self.path, dict(self.headers)))
        status, headers, body = PLAN.pop(0) if PLAN else (200, {}, {"meta": {}, "data": []})
        raw = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        for k, v in headers.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *args):
        pass


class ClientTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        SEEN.clear()
        PLAN.clear()
        self.g = GreyhoundAPI("k", base_url="http://127.0.0.1:%d/v1" % self.server.server_port, timeout=5)

    def query(self, i=-1):
        return {k: v[0] for k, v in parse_qs(urlsplit(SEEN[i][0]).query).items()}

    def test_every_method_reaches_its_documented_path(self):
        n = 0
        for name, fn in inspect.getmembers(GreyhoundAPI, inspect.isfunction):
            if name.startswith("_") or name in ("get", "paginate"):
                continue
            args = [7 for p in list(inspect.signature(fn).parameters.values())[1:] if p.default is p.empty]
            getattr(self.g, name)(*args)
            want = fn.__doc__.split("``GET ")[1].split("``")[0]
            got = urlsplit(SEEN[-1][0]).path
            for part, w in zip(got.split("/")[2:], want.split("/")[1:]):
                self.assertTrue(part == w or (w.startswith("{") and part == "7"), (name, got, want))
            self.assertEqual(len(got.split("/")[2:]), len(want.split("/")[1:]), name)
            n += 1
        self.assertGreaterEqual(n, 64)

    def test_key_and_parameters(self):
        self.g.races(ids=[1, 2], date_from=datetime.date(2026, 12, 1), is_handicap=True, region="GB")
        self.assertEqual(self.query(), {"ids": "1-2", "date_from": "2026-12-01", "is_handicap": "true", "region": "GB"})
        self.assertEqual({k.lower(): v for k, v in SEEN[-1][1].items()}["x-api-key"], "k")
        tz = datetime.timezone(datetime.timedelta(hours=7))
        self.g.latest_results(since=datetime.datetime(2026, 12, 24, 14, 0, tzinfo=tz))
        self.assertEqual(self.query()["since"], "2026-12-24T07:00:00Z")

    def test_unknown_filter_is_refused(self):
        with self.assertRaises(TypeError):
            self.g.races(regoin="GB")

    def test_pages(self):
        for how in (self.g.races, "/races"):
            PLAN[:] = [(200, {}, {"meta": {"next_cursor": "c1"}, "data": [1, 2]}), (200, {}, {"meta": {"next_cursor": None}, "data": [3]})]
            self.assertEqual(list(self.g.paginate(how, region="IE")), [1, 2, 3])
            self.assertEqual(self.query(), {"region": "IE", "cursor": "c1"})

    def test_error(self):
        PLAN[:] = [(404, {}, {"error": {"code": "not_found", "message": "No such race."}, "meta": {"request_id": "r1"}})]
        with self.assertRaises(GreyhoundAPIError) as c:
            self.g.race(1)
        self.assertEqual((c.exception.status, c.exception.code, c.exception.request_id, str(c.exception)), (404, "not_found", "r1", "No such race."))
        self.assertEqual(len(SEEN), 1)

    def test_waits_out_the_minute_limit(self):
        limit = {"Retry-After": "0", "X-RateLimit-Limit": "60", "X-RateLimit-Remaining": "0"}
        PLAN[:] = [(429, limit, {"error": {"code": "rate_limited", "message": "slow"}})]
        self.assertEqual(self.g.races()["data"], [])
        self.assertEqual((len(SEEN), self.g.rate_limit.limit), (2, 60))

    def test_never_retries_a_used_up_quota_or_a_long_wait(self):
        for headers, code in (({"Retry-After": "1"}, "quota_exceeded"), ({"Retry-After": "3600"}, "rate_limited")):
            SEEN.clear()
            PLAN[:] = [(429, headers, {"error": {"code": code, "message": "x"}})]
            with self.assertRaises(GreyhoundAPIError):
                self.g.races()
            self.assertEqual(len(SEEN), 1)

    def test_retries_a_server_error_then_gives_up(self):
        PLAN[:] = [(502, {}, b"<html>bad</html>")] * 3
        with self.assertRaises(GreyhoundAPIError) as c:
            self.g.races()
        self.assertEqual((len(SEEN), c.exception.status), (3, 502))

    def test_no_connection(self):
        g = GreyhoundAPI("k", base_url="http://127.0.0.1:9/v1", max_retries=0)
        with self.assertRaises(GreyhoundAPIError) as c:
            g.status()
        self.assertEqual(c.exception.code, "network_error")


if __name__ == "__main__":
    unittest.main()
