# @greyhoundapi/sdk for JavaScript and TypeScript

The official client for the **[GreyhoundAPI](https://greyhoundapi.com)**: greyhound racing data for Great Britain, Ireland and Australia.

- **All 80 endpoints**, grouped the way you would look for them: `races`, `dogs`, `tracks`
- **Full TypeScript types** for every filter and every field of every answer
- **No dependencies and no build step**: Node 18 or newer, or a modern browser
- **Looks after itself**: walks through pages, waits out the per-minute limit, and retries a dropped connection

## Install

```sh
npm install @greyhoundapi/sdk
```

## Get a key

Sign in at **[greyhoundapi.com](https://greyhoundapi.com)** and your free key is waiting in your account. It needs no card and does not run out. It reads yesterday's racing, at every track, so the examples marked "free key" below work straight away. The other plans open today, the full archive and the statistics: see [pricing](https://greyhoundapi.com/pricing).

Keep the key in an environment variable, not in your code:

```sh
export GREYHOUNDAPI_KEY="your key"
```

A key used in a web page can be read by anyone who opens it. Call the API from your own server instead.

## Quick start

Yesterday's British winners. This works on a free key.

```js
import { GreyhoundAPI } from "@greyhoundapi/sdk";

const gapi = new GreyhoundAPI({ apiKey: process.env.GREYHOUNDAPI_KEY });

const { data } = await gapi.results.yesterday({ region: "GB" });
for (const race of data) {
  const winner = race.result.positions[0];
  console.log(race.track.name, race.grade, winner.dog_name, winner.run_time_s);
}
```

## Answers and types

Every method resolves to `{ meta, data }`. `data` is the race, dog, track or list you asked for. `meta` has the `request_id`, `data_as_of`, and on a list `count` and `next_cursor`.

Any figure that is not known is `null`, and the types say so. In TypeScript:

```ts
import { GreyhoundAPI, Race, Runner } from "@greyhoundapi/sdk";

const gapi = new GreyhoundAPI({ apiKey: process.env.GREYHOUNDAPI_KEY! });

function firstTrap(race: Race): number | null {
  const runners: Runner[] = race.runners ?? [];
  return runners[0]?.trap ?? null;
}
```

A misspelt filter, or a region that does not exist, is an error in your editor before it is a request.

## Pages

A list gives up to 50 items at a time. `paginate` fetches the rest as you go, one call a page:

```js
const week = { region: "IE", date_from: "2026-12-01", date_to: "2026-12-07" };

for await (const race of gapi.paginate(gapi.races.list, week)) {
  console.log(race.race_id, race.distance_m);
}
```

A method that starts with an id is wrapped: `gapi.paginate((p) => gapi.dogs.form(dogId, p))`.

## Worked examples

**Trap win rates at a track, over the whole archive**

```js
const { data: tracks } = await gapi.tracks.list({ region: "GB" });
const romford = tracks.find((t) => t.name === "Romford");

const { meta, data: rows } = await gapi.results.breakdown({ by: "trap", track_id: romford.track_id, distance_m: 400 });
console.log(meta.races, "races");
for (const row of rows) console.log(row.label, row.races, `${row.share_pct}%`);
```

**Every run of a dog, however many pages that takes**

```js
const { data: dogs } = await gapi.dogs.search({ name: "Romeo Command" });

for await (const run of gapi.paginate((p) => gapi.dogs.form(dogs[0].dog_id, p))) {
  console.log(run.date_local, run.track, run.distance_m, run.position, run.run_time_s);
}
```

**Keep your own results up to date**

```js
let newest = "2026-12-24T09:00:00Z"; // the last one you stored

for await (const race of gapi.paginate(gapi.results.latest, { since: newest })) {
  await save(race); // your own function
  if (race.freshness.results_received > newest) newest = race.freshness.results_received;
}
```

**A race card with each dog's last runs** (Live Plus)

```js
const { data: cards } = await gapi.racecards.upcoming({ region: "AU", hours: 6, limit: 1 });

const { data: race } = await gapi.races.form(cards[0].race_id, { runs: 5 });
for (const runner of race.runners) console.log(runner.trap, runner.dog_name, runner.form.map((run) => run.position));
```

## Dates and ids

A date is text such as `"2026-12-24"`. `since` also takes a `Date`. Endpoints that take `ids` accept a list, up to 50 in one request:

```js
await gapi.races.list({ ids: [2765720978, 1237493697] });
```

## Errors and limits

```js
import { GreyhoundAPIError } from "@greyhoundapi/sdk";

try {
  await gapi.races.get(999999999);
} catch (err) {
  if (!(err instanceof GreyhoundAPIError)) throw err;
  console.error(err.status, err.code, err.message, err.requestId);
}
```

| Status | Code | What it means |
| --- | --- | --- |
| 401 | `unauthorized` | The key is missing or not recognised |
| 403 | `upgrade_required` | Your plan does not include this endpoint |
| 403 | `outside_sandbox_window` | A free key asked for a day it does not reach |
| 403 | `key_suspended` | The key's plan has ended |
| 404 | `not_found` | Nothing has that id |
| 409 | `result_not_available` | The race has no result yet |
| 422 | `invalid_param` | A filter has a value it cannot take; the message names it |
| 429 | `rate_limited` | Over the per-minute limit: the client waits and tries again |
| 429 | `quota_exceeded` | The day's or month's calls are used up: never retried |
| 5xx | `server_error` | Our side: the client tries again |
| none | `network_error` | No answer arrived: the client tries again |

`gapi.rateLimit` holds the per-minute allowance from the last answer. To change the waiting:

```js
new GreyhoundAPI({ apiKey, timeout: 30000, maxRetries: 2, maxWait: 60000 }); // maxRetries: 0 never waits
```

## Every method

### Racecards

| Method | What it gives | |
| --- | --- | --- |
| `racecards.today(params?)` | Today's cards, with runners |  |
| `racecards.upcoming(params?)` | Cards for the hours ahead |  |

### Results

| Method | What it gives | |
| --- | --- | --- |
| `results.today(params?)` | Today's results |  |
| `results.yesterday(params?)` | Yesterday's results |  |
| `results.search(params?)` | Search results, by dog, trainer, winning trap and more |  |
| `results.breakdown(params)` | Counts across the archive, by trap, track, going, layoff and more |  |
| `results.latest(params?)` | Results in the order they arrived |  |
| `results.leaderboards(params)` | Trainers, owners or dogs ranked by wins, runs or win rate |  |

### Races

| Method | What it gives | |
| --- | --- | --- |
| `races.list(params?)` | Search races by date, track, grade, distance or status |  |
| `races.get(raceId)` | One race in full |  |
| `races.runners(raceId)` | The runners of one race |  |
| `races.result(raceId)` | Finishing order, times, sectionals and dividends |  |
| `races.status(raceId)` | Scheduled, off, complete, void or abandoned |  |
| `races.changes(raceId, params)` | Every change to the card and the result |  |
| `races.nextRuns(raceId, params)` | How its dogs have run since |  |
| `races.precedents(raceId, params?)` | Earlier races most like this one | Live Plus |
| `races.field(raceId)` | The field side by side | Live Plus |
| `races.analysis(raceId)` | The figures behind the field, in one answer | Live Plus |
| `races.pace(raceId)` | Early speed of each runner | Live Plus |
| `races.conditions(raceId)` | How runners have done in these conditions | Live Plus |
| `races.form(raceId, params?)` | Recent runs of every runner, in one answer | Live Plus |
| `races.market(raceId)` | Starting and exchange prices |  |
| `races.marketHistory(raceId, params)` | Prices through the last three minutes |  |
| `races.markets(params)` | Current prices for the races about to start |  |
| `changes.list(params)` | What changed on any race: withdrawals, traps, start times and results |  |
| `changes.events(params)` | Every event of the last 30 days, for a server that was down |  |
| `changes.corrections(params)` | Past races, prices and dog ids that were corrected |  |

### Weather

| Method | What it gives | |
| --- | --- | --- |
| `races.weather(raceId)` | The weather at the track for that race |  |

### Meetings

| Method | What it gives | |
| --- | --- | --- |
| `meetings.list(params?)` | Search meetings |  |
| `meetings.today(params?)` | Today's meetings |  |
| `meetings.calendar(params?)` | Which tracks raced on which days |  |
| `meetings.analysis(meetingId)` | A whole meeting, worked through | Live Plus |
| `meetings.get(meetingId)` | One meeting and its races |  |

### Dogs

| Method | What it gives | |
| --- | --- | --- |
| `dogs.layoff(dogId)` | How the dog runs after a break | Live Plus |
| `dogs.trend(dogId, params?)` | Whether its times are improving | Live Plus |
| `dogs.search(params?)` | Find a dog by name, sire or dam |  |
| `dogs.get(dogId)` | One dog: breeding, connections and record |  |
| `dogs.form(dogId, params?)` | Every run on record |  |
| `dogs.trials(dogId, params?)` | Its trials |  |
| `dogs.entries(dogId)` | Where it runs next |  |
| `dogs.prices(dogId, params?)` | Its prices, run by run |  |
| `dogs.headToHead(dogId, rivalId)` | Every time two dogs have met |  |
| `dogs.pace(dogId)` | Its early speed, by track and trip | Live Plus |
| `dogs.stats(dogId, params?)` | Its record, split by trap, track and distance | Live Plus |
| `dogs.identity(dogId)` | Whether one dog is held as two records |  |

### Trainers

| Method | What it gives | |
| --- | --- | --- |
| `trainers.search(params)` | Find a trainer |  |
| `trainers.get(trainerId)` | One trainer |  |
| `trainers.runners(trainerId, params?)` | Runners ahead |  |
| `trainers.results(trainerId, params?)` | Results |  |
| `trainers.stats(trainerId, params?)` | Record, month by month and by track | Live Plus |

### Owners

| Method | What it gives | |
| --- | --- | --- |
| `owners.search(params)` | Find an owner |  |
| `owners.get(ownerId)` | One owner |  |
| `owners.stats(ownerId, params?)` | Record, month by month and by track | Live Plus |

### Tracks

| Method | What it gives | |
| --- | --- | --- |
| `tracks.list(params?)` | Every track |  |
| `tracks.get(trackId)` | One track: distances, location and timezone |  |
| `tracks.races(trackId, params?)` | Races at a track |  |
| `tracks.stats(trackId)` | Win rate of each trap, and track records |  |
| `tracks.trapHistory(trackId, params)` | Whether a trap wins more or less than it did |  |
| `tracks.standardTimes(trackId, params)` | A normal time and sectional, by distance and grade |  |
| `tracks.fastest(trackId, params)` | The fastest runs over one distance, in any period |  |
| `tracks.weatherEffect(trackId, params)` | What rain, wind and temperature do to times |  |

### Breeding

| Method | What it gives | |
| --- | --- | --- |
| `sires.list(params?)` | Sires, ranked or by name |  |
| `sires.stats(sireId)` | A sire's offspring in figures | Live Plus |
| `sires.progeny(sireId, params?)` | Its offspring |  |
| `dams.list(params?)` | Dams, ranked or by name |  |
| `dams.stats(damId)` | A dam's offspring in figures | Live Plus |
| `dams.progeny(damId, params?)` | Its offspring |  |

### Comments and write-ups

| Method | What it gives | |
| --- | --- | --- |
| `races.comments(raceId)` | What was said of each runner, as text and as events | Live Plus |
| `races.writeup(raceId)` | The written preview and report | Live Plus |
| `writeups.upcoming(params?)` | Previews of races ahead | Live Plus |
| `writeups.results(params?)` | Reports on finished races | Live Plus |
| `comments.vocabulary()` | Every event a comment can carry | Live Plus |

### Platform

| Method | What it gives | |
| --- | --- | --- |
| `status()` | How current the data is, by country |  |
| `coverage(params?)` | What was raced and what is held, day by day |  |
| `usage()` | What your key has used |  |
| `archive(params?)` | What the archive holds, by track and distance |  |
| `archiveCompleteness(params)` | How full each field is, by track and year | Every key |
| `reference()` | Codes and what they mean |  |
| `faq(params)` | Answers about keys, plans, limits, errors and the data | Every key |
| `faqAnswer(faqId)` | One answer by its id | Every key |

For anything newer than this version, call the path yourself: `gapi.request("GET", "/races", { params: { region: "GB" } })`.

## Moving from version 1

`sires.progeny` and `dams.progeny` take a `sire_id` or `dam_id`, not a name. Find it with `gapi.sires.list({ name })` or `gapi.dams.list({ name })`. Everything else works as it did, `paginate("/races", ...)` included.

## Tests

```sh
npm test
```

## Links

[Documentation](https://greyhoundapi.com/documentation) · [Changelog](https://greyhoundapi.com/documentation/changelog) · [Status](https://greyhoundapi.com/status) · [MIT licence](./LICENSE)
