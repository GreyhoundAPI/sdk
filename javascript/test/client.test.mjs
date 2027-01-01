// Run with: npm test   (no key and no network needed)
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { GreyhoundAPI, GreyhoundAPIError } from "../index.mjs";

const answer = (body, status = 200, headers = {}) => new Response(typeof body === "string" ? body : JSON.stringify(body), { status, headers });

function client(plan = [], opts = {}) {
  const seen = [];
  const fetch = async (url, init) => {
    seen.push({ url: new URL(url), init });
    const next = plan.length ? plan.shift() : answer({ meta: {}, data: [] });
    if (next instanceof Error) throw next;
    return next;
  };
  return { gapi: new GreyhoundAPI({ apiKey: "k", fetch, ...opts }), seen };
}

test("all 80 methods reach their own path, and every one is typed", async () => {
  const { gapi, seen } = client();
  const types = readFileSync(new URL("../index.d.ts", import.meta.url), "utf8");
  const own = ["status", "coverage", "usage", "archive", "reference", "archiveCompleteness", "faq", "faqAnswer"].map((n) => [n, gapi[n].bind(gapi), gapi[n].length]);
  for (const [group, value] of Object.entries(gapi)) {
    if (value && typeof value === "object") for (const [n, fn] of Object.entries(value)) if (typeof fn === "function") own.push([`${group}.${n}`, fn, fn.length]);
  }
  assert.equal(own.length, 80);
  for (const [name, fn] of own) {
    await fn(...(String(fn).includes("enc(") ? [7, 7] : []));
    assert.ok(types.includes(` ${name.split(".").pop()}(`), name);
  }
  assert.equal(new Set(seen.map((s) => s.url.pathname)).size, 80);
  assert.ok(seen.every((s) => s.init.headers["X-API-Key"] === "k" && s.init.headers["User-Agent"].startsWith("greyhoundapi-js/")));
});

test("filters: lists are joined, dates are UTC, empty ones are left out", async () => {
  const { gapi, seen } = client();
  await gapi.races.list({ ids: [1, 2], is_handicap: true, region: null, grade: "" });
  assert.equal(seen[0].url.search, "?ids=1-2&is_handicap=true");
  await gapi.results.latest({ since: new Date("2026-12-24T10:00:00.500Z") });
  assert.equal(seen[1].url.searchParams.get("since"), "2026-12-24T10:00:00Z");
});

test("paginate walks a method, a wrapped method and a path", async () => {
  const pages = () => [answer({ meta: { next_cursor: "b" }, data: [1, 2] }), answer({ meta: { next_cursor: null }, data: [3] })];
  for (const ask of [(g) => g.races.list, (g) => (p) => g.dogs.form(9, p), () => "/races"]) {
    const { gapi, seen } = client(pages());
    const got = [];
    for await (const x of gapi.paginate(ask(gapi), { limit: 2 })) got.push(x);
    assert.deepEqual(got, [1, 2, 3]);
    assert.equal(seen[1].url.searchParams.get("cursor"), "b");
    assert.equal(seen[1].url.searchParams.get("limit"), "2");
  }
});

test("errors carry the status, code and request id", async () => {
  const { gapi } = client([answer({ error: { code: "not_found", message: "No such race" } }, 404, { "X-Request-Id": "req_1" })]);
  await assert.rejects(gapi.races.get(1), (e) => e instanceof GreyhoundAPIError && e.status === 404 && e.code === "not_found" && e.requestId === "req_1" && e.message === "No such race");
});

test("waits out the minute limit, never a used-up quota", async () => {
  const slow = client([answer({ error: { code: "rate_limited" } }, 429, { "Retry-After": "0" })]);
  await slow.gapi.status();
  assert.equal(slow.seen.length, 2);
  const spent = client([answer({ error: { code: "quota_exceeded" } }, 429, { "Retry-After": "0" })]);
  await assert.rejects(spent.gapi.status(), { code: "quota_exceeded" });
  assert.equal(spent.seen.length, 1);
  const long = client([answer({ error: { code: "rate_limited" } }, 429, { "Retry-After": "90" })]);
  await assert.rejects(long.gapi.status(), { code: "rate_limited" });
  assert.equal(long.seen.length, 1);
});

test("retries a dropped connection and a 5xx, then gives up", async () => {
  const ok = client([new TypeError("gone"), answer("<html>", 502)]);
  await ok.gapi.status();
  assert.equal(ok.seen.length, 3);
  const off = client([new TypeError("gone")], { maxRetries: 0 });
  await assert.rejects(off.gapi.status(), { code: "network_error" });
});

test("keeps the allowance from the last answer", async () => {
  const { gapi } = client([answer({ meta: {}, data: {} }, 200, { "X-RateLimit-Limit": "120", "X-RateLimit-Remaining": "119", "X-RateLimit-Reset": "2026-12-24T10:01:00Z" })]);
  await gapi.status();
  assert.deepEqual(gapi.rateLimit, { limit: 120, remaining: 119, reset: "2026-12-24T10:01:00Z" });
});
