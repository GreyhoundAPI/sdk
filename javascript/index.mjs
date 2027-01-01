/**
 * @greyhoundapi/sdk: official JavaScript and TypeScript client for the GreyhoundAPI,
 * greyhound racing data for Great Britain, Australia and Ireland.
 *
 * Works in Node 18+ and modern browsers. No dependencies.
 *
 *   import { GreyhoundAPI } from "@greyhoundapi/sdk";
 *
 *   const gapi = new GreyhoundAPI({ apiKey: process.env.GREYHOUNDAPI_KEY });
 *   const { data } = await gapi.results.yesterday({ region: "GB" });
 *   console.log(data[0].track.name, data[0].result.positions[0].dog_name);
 *
 * Documentation: https://greyhoundapi.com/documentation
 */

const VERSION = "2.2.0";
const DEFAULT_BASE_URL = "https://api.greyhoundapi.com/v1";

/** Thrown for any answer that is not a success, or when nothing answered. */
export class GreyhoundAPIError extends Error {
  constructor(message, { status, code, requestId, details } = {}) {
    super(message);
    this.name = "GreyhoundAPIError";
    this.status = status;
    this.code = code;
    this.requestId = requestId;
    this.details = details;
  }
}

export class GreyhoundAPI {
  /**
   * @param {object}       opts
   * @param {string}       opts.apiKey             Your API key.
   * @param {string}       [opts.baseUrl]          Override the API's address.
   * @param {typeof fetch} [opts.fetch]            Your own fetch, for testing.
   * @param {number}       [opts.timeout=30000]    Milliseconds to wait for an answer.
   * @param {number}       [opts.maxRetries=2]     Tries again after a dropped connection, a 5xx answer or the per-minute limit.
   * @param {number}       [opts.maxWait=60000]    The longest pause before one retry, in milliseconds.
   */
  constructor({ apiKey, baseUrl = DEFAULT_BASE_URL, fetch: fetchImpl, timeout = 30000, maxRetries = 2, maxWait = 60000 } = {}) {
    if (!apiKey) throw new Error("GreyhoundAPI: `apiKey` is required.");
    this.apiKey = apiKey;
    this.baseUrl = String(baseUrl).replace(/\/+$/, "");
    this._fetch = fetchImpl || (globalThis.fetch && globalThis.fetch.bind(globalThis));
    if (!this._fetch) throw new Error("GreyhoundAPI: no global fetch, pass `fetch` (Node before 18).");
    this.timeout = timeout;
    this.maxRetries = maxRetries;
    this.maxWait = maxWait;
    /** The per-minute allowance, as the last answer gave it. */
    this.rateLimit = { limit: null, remaining: null, reset: null };

    this.racecards = {
      today: (params) => this.request("GET", "/racecards/today", { params }),
      upcoming: (params) => this.request("GET", "/racecards/upcoming", { params }),
    };
    this.races = {
      list: (params) => this.request("GET", "/races", { params }),
      get: (raceId) => this.request("GET", `/races/${enc(raceId)}`),
      runners: (raceId) => this.request("GET", `/races/${enc(raceId)}/runners`),
      weather: (raceId) => this.request("GET", `/races/${enc(raceId)}/weather`),
      comments: (raceId) => this.request("GET", `/races/${enc(raceId)}/comments`),
      writeup: (raceId) => this.request("GET", `/races/${enc(raceId)}/writeup`),
      result: (raceId) => this.request("GET", `/races/${enc(raceId)}/result`),
      status: (raceId) => this.request("GET", `/races/${enc(raceId)}/status`),
      precedents: (raceId, params) => this.request("GET", `/races/${enc(raceId)}/precedents`, { params }),
      field: (raceId, params) => this.request("GET", `/races/${enc(raceId)}/field`, { params }),
      analysis: (raceId) => this.request("GET", `/races/${enc(raceId)}/analysis`),
      pace: (raceId) => this.request("GET", `/races/${enc(raceId)}/pace`),
      conditions: (raceId) => this.request("GET", `/races/${enc(raceId)}/conditions`),
      form: (raceId, params) => this.request("GET", `/races/${enc(raceId)}/form`, { params }),
      market: (raceId) => this.request("GET", `/races/${enc(raceId)}/market`),
      changes: (raceId, params) => this.request("GET", `/races/${enc(raceId)}/changes`, { params }),
      nextRuns: (raceId, params) => this.request("GET", `/races/${enc(raceId)}/next-runs`, { params }),
      marketHistory: (raceId, params) => this.request("GET", `/races/${enc(raceId)}/market/history`, { params }),
      markets: (params) => this.request("GET", "/markets", { params }),
    };
    this.writeups = {
      upcoming: (params) => this.request("GET", "/writeups/upcoming", { params }),
      results: (params) => this.request("GET", "/writeups/results", { params }),
    };
    this.comments = {
      vocabulary: () => this.request("GET", "/comments/vocabulary"),
    };
    this.dogs = {
      layoff: (dogId) => this.request("GET", `/dogs/${enc(dogId)}/layoff`),
      trend: (dogId, params) => this.request("GET", `/dogs/${enc(dogId)}/trend`, { params }),
      search: (params) => this.request("GET", "/dogs/search", { params }),
      get: (dogId) => this.request("GET", `/dogs/${enc(dogId)}`),
      form: (dogId, params) => this.request("GET", `/dogs/${enc(dogId)}/form`, { params }),
      trials: (dogId, params) => this.request("GET", `/dogs/${enc(dogId)}/trials`, { params }),
      entries: (dogId) => this.request("GET", `/dogs/${enc(dogId)}/entries`),
      prices: (dogId, params) => this.request("GET", `/dogs/${enc(dogId)}/prices`, { params }),
      headToHead: (dogId, rivalId) => this.request("GET", `/dogs/${enc(dogId)}/head-to-head/${enc(rivalId)}`),
      pace: (dogId) => this.request("GET", `/dogs/${enc(dogId)}/pace`),
      stats: (dogId, params) => this.request("GET", `/dogs/${enc(dogId)}/stats`, { params }),
      identity: (dogId) => this.request("GET", `/dogs/${enc(dogId)}/identity`),
    };
    this.results = {
      today: (params) => this.request("GET", "/results/today", { params }),
      yesterday: (params) => this.request("GET", "/results/yesterday", { params }),
      search: (params) => this.request("GET", "/results", { params }),
      breakdown: (params) => this.request("GET", "/results/breakdown", { params }),
      latest: (params) => this.request("GET", "/results/latest", { params }),
      leaderboards: (params) => this.request("GET", "/leaderboards", { params }),
    };
    this.changes = {
      list: (params) => this.request("GET", "/changes", { params }),
      events: (params) => this.request("GET", "/events", { params }),
      corrections: (params) => this.request("GET", "/corrections", { params }),
    };
    this.meetings = {
      list: (params) => this.request("GET", "/meetings", { params }),
      today: (params) => this.request("GET", "/meetings/today", { params }),
      calendar: (params) => this.request("GET", "/meetings/calendar", { params }),
      analysis: (meetingId) => this.request("GET", `/meetings/${enc(meetingId)}/analysis`),
      get: (meetingId) => this.request("GET", `/meetings/${enc(meetingId)}`),
    };
    this.trainers = {
      search: (params) => this.request("GET", "/trainers/search", { params }),
      get: (trainerId) => this.request("GET", `/trainers/${enc(trainerId)}`),
      runners: (trainerId, params) => this.request("GET", `/trainers/${enc(trainerId)}/runners`, { params }),
      results: (trainerId, params) => this.request("GET", `/trainers/${enc(trainerId)}/results`, { params }),
      stats: (trainerId, params) => this.request("GET", `/trainers/${enc(trainerId)}/stats`, { params }),
    };
    this.owners = {
      search: (params) => this.request("GET", "/owners/search", { params }),
      get: (ownerId) => this.request("GET", `/owners/${enc(ownerId)}`),
      stats: (ownerId, params) => this.request("GET", `/owners/${enc(ownerId)}/stats`, { params }),
    };
    this.tracks = {
      list: (params) => this.request("GET", "/tracks", { params }),
      get: (trackId) => this.request("GET", `/tracks/${enc(trackId)}`),
      races: (trackId, params) => this.request("GET", `/tracks/${enc(trackId)}/races`, { params }),
      stats: (trackId) => this.request("GET", `/tracks/${enc(trackId)}/stats`),
      trapHistory: (trackId, params) => this.request("GET", `/tracks/${enc(trackId)}/trap-history`, { params }),
      standardTimes: (trackId, params) => this.request("GET", `/tracks/${enc(trackId)}/standard-times`, { params }),
      fastest: (trackId, params) => this.request("GET", `/tracks/${enc(trackId)}/fastest`, { params }),
      weatherEffect: (trackId, params) => this.request("GET", `/tracks/${enc(trackId)}/weather-effect`, { params }),
    };
    this.sires = {
      list: (params) => this.request("GET", "/sires", { params }),
      stats: (sireId) => this.request("GET", `/sires/${enc(sireId)}/stats`),
      progeny: (sireId, params) => this.request("GET", `/sires/${enc(sireId)}/progeny`, { params }),
    };
    this.dams = {
      list: (params) => this.request("GET", "/dams", { params }),
      stats: (damId) => this.request("GET", `/dams/${enc(damId)}/stats`),
      progeny: (damId, params) => this.request("GET", `/dams/${enc(damId)}/progeny`, { params }),
    };
  }

  status() { return this.request("GET", "/status"); }
  coverage(params) { return this.request("GET", "/coverage", { params }); }
  usage() { return this.request("GET", "/usage"); }
  archive(params) { return this.request("GET", "/archive", { params }); }
  reference() { return this.request("GET", "/reference"); }
  faqAnswer(faqId) { return this.request("GET", `/faq/${enc(faqId)}`); }
  faq(params) { return this.request("GET", "/faq", { params }); }
  archiveCompleteness(params) { return this.request("GET", "/archive/completeness", { params }); }

  /**
   * Call any path. Resolves to the whole answer, `{ meta, data }`.
   * @param {string} method
   * @param {string} path   Such as "/races".
   * @param {{ params?: Record<string, any> }} [opts]
   */
  async request(method, path, { params } = {}) {
    const url = new URL(this.baseUrl + path);
    for (const [name, value] of Object.entries(params || {})) {
      if (value === undefined || value === null || value === "") continue;
      url.searchParams.set(name, Array.isArray(value) ? value.join("-") : value instanceof Date ? value.toISOString().slice(0, 19) + "Z" : String(value));
    }
    for (let attempt = 0; ; attempt++) {
      try {
        return await this._once(method, url);
      } catch (err) {
        const pause = this._pause(err, attempt);
        if (pause === null) throw err;
        await new Promise((done) => setTimeout(done, pause));
      }
    }
  }

  _pause(err, attempt) {
    if (!(err instanceof GreyhoundAPIError) || attempt >= this.maxRetries) return null;
    let pause;
    if (err.status === 429) {
      if (err.code === "quota_exceeded") return null;
      const asked = err.details && err.details.retry_after;
      pause = typeof asked === "number" ? asked * 1000 : 60500 - (Date.now() % 60000);
    } else if (err.code === "network_error" || err.status >= 500) {
      pause = 500 * 2 ** attempt;
    } else {
      return null;
    }
    return pause <= this.maxWait ? pause : null;
  }

  async _once(method, url) {
    const stop = new AbortController();
    const timer = setTimeout(() => stop.abort(), this.timeout);
    let res, text;
    try {
      const headers = { "X-API-Key": this.apiKey, Accept: "application/json" };
      // A browser sends its own User-Agent and does not let a page set one.
      if (typeof process !== "undefined" && process.versions && process.versions.node) headers["User-Agent"] = `greyhoundapi-js/${VERSION}`;
      res = await this._fetch(url, { method, headers, signal: stop.signal });
      text = await res.text();
    } catch (e) {
      throw new GreyhoundAPIError(e && e.name === "AbortError" ? `Request timed out after ${this.timeout}ms` : `Request failed: ${e && e.message}`, { code: "network_error" });
    } finally {
      clearTimeout(timer);
    }
    const head = (name) => (res.headers && res.headers.get ? res.headers.get(name) : null);
    if (head("X-RateLimit-Limit") !== null) {
      this.rateLimit = { limit: Number(head("X-RateLimit-Limit")), remaining: Number(head("X-RateLimit-Remaining")), reset: head("X-RateLimit-Reset") };
    }
    let body = null;
    try { body = JSON.parse(text); } catch { /* not JSON: dealt with below */ }
    if (!res.ok) {
      const details = { ...((body && body.error) || {}) };
      const after = head("Retry-After");
      if (after !== null && after !== "" && Number.isFinite(Number(after))) details.retry_after = Number(after);
      throw new GreyhoundAPIError(details.message || `HTTP ${res.status}`, {
        status: res.status,
        code: details.code,
        requestId: (body && body.meta && body.meta.request_id) || head("X-Request-Id") || undefined,
        details,
      });
    }
    if (body === null || typeof body !== "object") throw new GreyhoundAPIError("The answer was not JSON.", { status: res.status, code: "bad_response" });
    return body;
  }

  /**
   * Every item of a list, fetching the next page only when it is needed.
   *
   *   for await (const race of gapi.paginate(gapi.races.list, { region: "GB" })) { ... }
   *   for await (const run of gapi.paginate((p) => gapi.dogs.form(dogId, p))) { ... }
   *
   * @param {string | ((params: object) => Promise<object>)} method  A list method, or a path such as "/races".
   * @param {Record<string, any>} [params]
   */
  async *paginate(method, params = {}) {
    let cursor = params.cursor;
    for (;;) {
      const ask = cursor ? { ...params, cursor } : { ...params };
      const page = typeof method === "function" ? await method(ask) : await this.request("GET", method, { params: ask });
      if (!Array.isArray(page.data)) throw new TypeError("paginate needs a list endpoint");
      yield* page.data;
      const next = page.meta && page.meta.next_cursor;
      if (!next || next === cursor) return;
      cursor = next;
    }
  }
}

function enc(value) { return encodeURIComponent(String(value)); }

export default GreyhoundAPI;
