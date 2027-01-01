# GreyhoundAPI client libraries

**Greyhound racing data for Great Britain, Ireland and Australia, in Python, JavaScript, PHP and Go.**

Racecards, results, sectional times, dogs, trainers, tracks, breeding and weather, from [GreyhoundAPI](https://greyhoundapi.com). One call away, already typed, with nothing else to install.

[Get a free key](https://greyhoundapi.com) · [Documentation](https://greyhoundapi.com/documentation) · [Python](./python/README.md) · [JavaScript and TypeScript](./javascript/README.md) · [PHP](./php/README.md) · [Go](./go/README.md)

```python
from greyhoundapi import GreyhoundAPI

gapi = GreyhoundAPI(api_key="...")

for race in gapi.results_yesterday(region="GB")["data"]:
    winner = race["result"]["positions"][0]
    print(race["track"]["name"], race["grade"], winner["dog_name"], winner["run_time_s"])
```

## Contents

- [What you get](#what-you-get)
- [Install](#install)
- [Get a key](#get-a-key)
- [Your first call, in each language](#your-first-call-in-each-language)
- [What comes back](#what-comes-back)
- [What you can ask](#what-you-can-ask)
- [Worked examples](#worked-examples)
- [Every endpoint](#every-endpoint)
- [Pages, limits and errors](#pages-limits-and-errors)
- [Reading the data](#reading-the-data)
- [Live results, webhooks and AI assistants](#live-results-webhooks-and-ai-assistants)
- [Moving from version 1](#moving-from-version-1)

## What you get

**The data**

| Country | Results from |
| --- | --- |
| Great Britain | 2012 |
| Ireland | 1999 |
| Australia | 1990 |

For each race: the card, finishing order, times, sectionals, distances beaten, weights, grade, going, weather at the track, trainers and owners. For each dog: every run on record, breeding, trials and what comes next.

Not every figure is recorded everywhere: older years hold fewer than recent ones, and sire and dam statistics cover British and recent Irish racing. `coverage` and `archive` say exactly what is held, by country, track and day.

**The clients**

- **All 80 endpoints** in all four languages, one method each
- **Typed answers** in Python, TypeScript and Go: your editor knows every field
- **Paging done for you**: loop over a list and the next page is fetched when you reach it
- **Limits handled**: the per-minute limit is waited out, a dropped connection is tried again, a used-up quota is reported at once
- **No dependencies** and no build step in any of them
- **Tested**: every method against its documented address, and every type against real answers

| | Needs | Folder |
| --- | --- | --- |
| Python | 3.9 or newer | [`python/`](./python) |
| JavaScript, TypeScript | Node 18 or newer, or a browser | [`javascript/`](./javascript) |
| PHP | 7.4 or newer, with curl | [`php/`](./php) |
| Go | 1.18 or newer | [`go/`](./go) |

## Install

PHP installs by name. The others install straight from this repository.

**Python**

```sh
pip install greyhoundapi
```

**JavaScript and TypeScript**

```sh
npm install @greyhoundapi/sdk
```

**PHP**

```sh
composer require greyhoundapi/sdk
```

**Go**

```sh
go get github.com/GreyhoundAPI/sdk/go@main
```

## Get a key

Sign in at **[greyhoundapi.com](https://greyhoundapi.com)** and your free key is waiting in your account. It needs no card and does not run out. It reads yesterday's racing, at every track, so the examples marked "free key" below work straight away. The other plans open today, the full archive and the statistics: see [pricing](https://greyhoundapi.com/pricing).

Keep the key in an environment variable, not in your code:

```sh
export GREYHOUNDAPI_KEY="your key"
```

## Your first call, in each language

Yesterday's British winners. This works on a free key.

**Python**

```python
import os
from greyhoundapi import GreyhoundAPI

gapi = GreyhoundAPI(api_key=os.environ["GREYHOUNDAPI_KEY"])

for race in gapi.results_yesterday(region="GB")["data"]:
    winner = race["result"]["positions"][0]
    print(race["track"]["name"], winner["dog_name"], winner["run_time_s"])
```

**JavaScript**

```js
import { GreyhoundAPI } from "@greyhoundapi/sdk";

const gapi = new GreyhoundAPI({ apiKey: process.env.GREYHOUNDAPI_KEY });

const { data } = await gapi.results.yesterday({ region: "GB" });
for (const race of data) {
  const winner = race.result.positions[0];
  console.log(race.track.name, winner.dog_name, winner.run_time_s);
}
```

**PHP**

```php
<?php
require 'vendor/autoload.php';

$gapi = new \GreyhoundApi\Client(getenv('GREYHOUNDAPI_KEY'));

foreach ($gapi->resultsYesterday(['region' => 'GB'])['data'] as $race) {
    $winner = $race['result']['positions'][0];
    echo $race['track']['name'], ' ', $winner['dog_name'], ' ', $winner['run_time_s'], "\n";
}
```

**Go**

```go
package main

import (
	"fmt"
	"log"
	"os"

	greyhoundapi "github.com/GreyhoundAPI/sdk/go"
)

func main() {
	gapi := greyhoundapi.New(os.Getenv("GREYHOUNDAPI_KEY"))

	races, err := greyhoundapi.Decode[[]greyhoundapi.Race](
		gapi.ResultsYesterday(greyhoundapi.Params{"region": "GB"}))
	if err != nil {
		log.Fatal(err)
	}
	for _, race := range races {
		winner := race.Result.Positions[0]
		fmt.Println(*race.Track.Name, *winner.DogName, greyhoundapi.Value(winner.RunTimeS))
	}
}
```

## What comes back

Every answer has two parts: `data` is what you asked for, `meta` is about the answer. This is one race, shortened:

```json
{
  "meta": { "request_id": "req_8f2ac1" },
  "data": {
    "race_id": 3901045645,
    "region": "AU",
    "track": { "track_id": 3524402570, "name": "Cannington", "timezone": "Australia/Perth" },
    "race_number": 12,
    "grade": "FF",
    "distance_m": 381,
    "going": "Good",
    "scheduled_start": { "utc": "2026-12-12T14:37:00Z", "local": "2026-12-12T22:37:00+08:00" },
    "status": "complete",
    "result": {
      "positions": [
        {
          "position": 1,
          "trap": 8,
          "dog_id": 2416167742,
          "dog_name": "Hello Cindy Lou",
          "trainer": { "trainer_id": 60342641, "name": "Cosi Dagostino" },
          "sectional_s": 6.59,
          "run_time_s": 21.95,
          "avg_speed_kmh": 62.49,
          "weight_kg": 26.5,
          "btn": { "lengths": 0 }
        }
      ]
    }
  }
}
```

## What you can ask

| Question | Method |
| --- | --- |
| Which trap wins most at Romford over 400 metres? | `results_breakdown`, `track_stats` |
| How has this dog run at this track and distance? | `dog_form`, `dog_stats` |
| Is it getting faster? | `dog_trend` |
| Who leads early in this field? | `race_pace` |
| Have these two dogs met before? | `dog_head_to_head` |
| How does it run after a month off? | `dog_layoff` |
| Which sires throw the most winners? | `sires`, `sire_stats` |
| How is this kennel doing this year? | `trainer_stats` |
| Was it raining when they ran? | `race_weather` |
| What has finished since I last looked? | `latest_results` |
| Have the dogs of this race won since? | `race_next_runs` |
| Has a trap stopped winning? | `track_trap_history` |
| Which races changed since I last looked? | `races` with `updated_since`, `race_changes` |
| What changed on any card since I last looked? | `changes` |
| Which trainers win most at this track? | `leaderboards` |
| What is a normal time for this distance and grade? | `track_standard_times` |
| What does rain do to times here? | `track_weather_effect` |
| Which tracks have sectionals for every year I want to test? | `archive_completeness` |
| What happened to each dog in the race? | `race_comments`, `race_writeup` |

People use it for form tools, kennel and breeding records and model training sets.

## Worked examples

Shown in Python here. The [JavaScript](./javascript/README.md#worked-examples), [PHP](./php/README.md#worked-examples) and [Go](./go/README.md#worked-examples) guides have the same ones in their own language.

**Trap win rates at a track, over the whole archive**

```python
track = next(t for t in gapi.tracks(region="GB")["data"] if t["name"] == "Romford")
answer = gapi.results_breakdown("trap", track_id=track["track_id"], distance_m=400)

print(answer["meta"]["races"], "races")
for row in answer["data"]:
    print(row["label"], row["races"], f'{row["share_pct"]}%')
```

```text
11745 races
Trap 1 2326 19.8%
Trap 2 2020 17.2%
Trap 3 1867 15.9%
Trap 4 1773 15.1%
Trap 5 1809 15.4%
Trap 6 1950 16.6%
```

**Every run of a dog, however many pages that takes**

```python
dog = gapi.search_dogs(name="Romeo Command")["data"][0]

for run in gapi.paginate(gapi.dog_form, dog["dog_id"]):
    print(run["date_local"], run["track"], run["distance_m"], run["position"], run["run_time_s"])
```

**Keep your own results up to date**

```python
newest = "2026-12-24T09:00:00Z"   # the last one you stored

for race in gapi.paginate(gapi.latest_results, since=newest):
    save(race)                    # your own function
    newest = max(newest, race["freshness"]["results_received"])
```

## Every endpoint

The names are the same in every language, in that language's own style: `dog_form` is `dogForm` in PHP, `DogForm` in Go and `dogs.form` in JavaScript. Those marked Live Plus need that plan.

<details>
<summary><b>Show all 80</b></summary>

| Endpoint | What it gives | Python, PHP and Go | JavaScript | |
| --- | --- | --- | --- | --- |
| **Racecards** | | | | |
| `/racecards/today` | Today's cards, with runners | `racecards_today` | `racecards.today` |  |
| `/racecards/upcoming` | Cards for the hours ahead | `racecards_upcoming` | `racecards.upcoming` |  |
| **Results** | | | | |
| `/results/today` | Today's results | `results_today` | `results.today` |  |
| `/results/yesterday` | Yesterday's results | `results_yesterday` | `results.yesterday` |  |
| `/results` | Search results, by dog, trainer, winning trap and more | `results` | `results.search` |  |
| `/results/breakdown` | Counts across the archive, by trap, track, going, layoff and more | `results_breakdown` | `results.breakdown` |  |
| `/results/latest` | Results in the order they arrived | `latest_results` | `results.latest` |  |
| `/leaderboards` | Trainers, owners or dogs ranked by wins, runs or win rate | `leaderboards` | `results.leaderboards` |  |
| **Races** | | | | |
| `/races` | Search races by date, track, grade, distance or status | `races` | `races.list` |  |
| `/races/{race_id}` | One race in full | `race` | `races.get` |  |
| `/races/{race_id}/runners` | The runners of one race | `race_runners` | `races.runners` |  |
| `/races/{race_id}/result` | Finishing order, times, sectionals and dividends | `race_result` | `races.result` |  |
| `/races/{race_id}/status` | Scheduled, off, complete, void or abandoned | `race_status` | `races.status` |  |
| `/races/{race_id}/changes` | Every change to the card and the result | `race_changes` | `races.changes` |  |
| `/races/{race_id}/next-runs` | How its dogs have run since | `race_next_runs` | `races.nextRuns` |  |
| `/races/{race_id}/precedents` | Earlier races most like this one | `race_precedents` | `races.precedents` | Live Plus |
| `/races/{race_id}/field` | The field side by side | `race_field` | `races.field` | Live Plus |
| `/races/{race_id}/analysis` | The figures behind the field, in one answer | `race_analysis` | `races.analysis` | Live Plus |
| `/races/{race_id}/pace` | Early speed of each runner | `race_pace` | `races.pace` | Live Plus |
| `/races/{race_id}/conditions` | How runners have done in these conditions | `race_conditions` | `races.conditions` | Live Plus |
| `/races/{race_id}/form` | Recent runs of every runner, in one answer | `race_form` | `races.form` | Live Plus |
| `/races/{race_id}/market` | Starting and exchange prices | `race_market` | `races.market` |  |
| `/races/{race_id}/market/history` | Prices through the last three minutes | `race_market_history` | `races.marketHistory` |  |
| `/markets` | Current prices for the races about to start | `markets` | `races.markets` |  |
| `/changes` | What changed on any race: withdrawals, traps, start times and results | `changes` | `changes.list` |  |
| `/events` | Every event of the last 30 days, for a server that was down | `events` | `changes.events` |  |
| `/corrections` | Past races, prices and dog ids that were corrected | `corrections` | `changes.corrections` |  |
| **Weather** | | | | |
| `/races/{race_id}/weather` | The weather at the track for that race | `race_weather` | `races.weather` |  |
| **Meetings** | | | | |
| `/meetings` | Search meetings | `meetings` | `meetings.list` |  |
| `/meetings/today` | Today's meetings | `meetings_today` | `meetings.today` |  |
| `/meetings/calendar` | Which tracks raced on which days | `meetings_calendar` | `meetings.calendar` |  |
| `/meetings/{meeting_id}/analysis` | A whole meeting, worked through | `meeting_analysis` | `meetings.analysis` | Live Plus |
| `/meetings/{meeting_id}` | One meeting and its races | `meeting` | `meetings.get` |  |
| **Dogs** | | | | |
| `/dogs/{dog_id}/layoff` | How the dog runs after a break | `dog_layoff` | `dogs.layoff` | Live Plus |
| `/dogs/{dog_id}/trend` | Whether its times are improving | `dog_trend` | `dogs.trend` | Live Plus |
| `/dogs/search` | Find a dog by name, sire or dam | `search_dogs` | `dogs.search` |  |
| `/dogs/{dog_id}` | One dog: breeding, connections and record | `dog` | `dogs.get` |  |
| `/dogs/{dog_id}/form` | Every run on record | `dog_form` | `dogs.form` |  |
| `/dogs/{dog_id}/trials` | Its trials | `dog_trials` | `dogs.trials` |  |
| `/dogs/{dog_id}/entries` | Where it runs next | `dog_entries` | `dogs.entries` |  |
| `/dogs/{dog_id}/prices` | Its prices, run by run | `dog_prices` | `dogs.prices` |  |
| `/dogs/{dog_id}/head-to-head/{rival_id}` | Every time two dogs have met | `dog_head_to_head` | `dogs.headToHead` |  |
| `/dogs/{dog_id}/pace` | Its early speed, by track and trip | `dog_pace` | `dogs.pace` | Live Plus |
| `/dogs/{dog_id}/stats` | Its record, split by trap, track and distance | `dog_stats` | `dogs.stats` | Live Plus |
| `/dogs/{dog_id}/identity` | Whether one dog is held as two records | `dog_identity` | `dogs.identity` |  |
| **Trainers** | | | | |
| `/trainers/search` | Find a trainer | `search_trainers` | `trainers.search` |  |
| `/trainers/{trainer_id}` | One trainer | `trainer` | `trainers.get` |  |
| `/trainers/{trainer_id}/runners` | Runners ahead | `trainer_runners` | `trainers.runners` |  |
| `/trainers/{trainer_id}/results` | Results | `trainer_results` | `trainers.results` |  |
| `/trainers/{trainer_id}/stats` | Record, month by month and by track | `trainer_stats` | `trainers.stats` | Live Plus |
| **Owners** | | | | |
| `/owners/search` | Find an owner | `search_owners` | `owners.search` |  |
| `/owners/{owner_id}` | One owner | `owner` | `owners.get` |  |
| `/owners/{owner_id}/stats` | Record, month by month and by track | `owner_stats` | `owners.stats` | Live Plus |
| **Tracks** | | | | |
| `/tracks` | Every track | `tracks` | `tracks.list` |  |
| `/tracks/{track_id}` | One track: distances, location and timezone | `track` | `tracks.get` |  |
| `/tracks/{track_id}/races` | Races at a track | `track_races` | `tracks.races` |  |
| `/tracks/{track_id}/stats` | Win rate of each trap, and track records | `track_stats` | `tracks.stats` |  |
| `/tracks/{track_id}/trap-history` | Whether a trap wins more or less than it did | `track_trap_history` | `tracks.trapHistory` |  |
| `/tracks/{track_id}/standard-times` | A normal time and sectional, by distance and grade | `track_standard_times` | `tracks.standardTimes` |  |
| `/tracks/{track_id}/fastest` | The fastest runs over one distance, in any period | `track_fastest` | `tracks.fastest` |  |
| `/tracks/{track_id}/weather-effect` | What rain, wind and temperature do to times | `track_weather_effect` | `tracks.weatherEffect` |  |
| **Breeding** | | | | |
| `/sires` | Sires, ranked or by name | `sires` | `sires.list` |  |
| `/sires/{sire_id}/stats` | A sire's offspring in figures | `sire_stats` | `sires.stats` | Live Plus |
| `/sires/{sire_id}/progeny` | Its offspring | `sire_progeny` | `sires.progeny` |  |
| `/dams` | Dams, ranked or by name | `dams` | `dams.list` |  |
| `/dams/{dam_id}/stats` | A dam's offspring in figures | `dam_stats` | `dams.stats` | Live Plus |
| `/dams/{dam_id}/progeny` | Its offspring | `dam_progeny` | `dams.progeny` |  |
| **Comments and write-ups** | | | | |
| `/races/{race_id}/comments` | What was said of each runner, as text and as events | `race_comments` | `races.comments` | Live Plus |
| `/races/{race_id}/writeup` | The written preview and report | `race_writeup` | `races.writeup` | Live Plus |
| `/writeups/upcoming` | Previews of races ahead | `writeups_upcoming` | `writeups.upcoming` | Live Plus |
| `/writeups/results` | Reports on finished races | `writeups_results` | `writeups.results` | Live Plus |
| `/comments/vocabulary` | Every event a comment can carry | `comments_vocabulary` | `comments.vocabulary` | Live Plus |
| **Platform** | | | | |
| `/status` | How current the data is, by country | `status` | `status` |  |
| `/coverage` | What was raced and what is held, day by day | `coverage` | `coverage` |  |
| `/usage` | What your key has used | `usage` | `usage` |  |
| `/archive` | What the archive holds, by track and distance | `archive` | `archive` |  |
| `/archive/completeness` | How full each field is, by track and year | `archive_completeness` | `archiveCompleteness` | Every key |
| `/reference` | Codes and what they mean | `reference` | `reference` |  |
| `/faq` | Answers about keys, plans, limits, errors and the data | `faq` | `faq` | Every key |
| `/faq/{faq_id}` | One answer by its id | `faq_answer` | `faqAnswer` | Every key |

</details>

Each filter and field is explained in the [documentation](https://greyhoundapi.com/documentation), where you can also try every call in the browser.

## Pages, limits and errors

**Pages.** A list gives up to 50 items at a time, with `meta.next_cursor` when there are more. `paginate` follows it for you. Each page counts as one call.

**Limits.** Each plan has calls per minute and calls per day or month. At the per-minute limit the clients wait for the next minute and carry on. Your key's own figures are in `usage`, and calling `usage` is a good first check that a key works.

**Errors.** Anything that is not a success is raised as an error with the status, a code, a message and the request id. Quote the request id if you write to us.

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

## Reading the data

- **Ids stay the same.** A dog, race, track or trainer keeps its id, so you can store it and join on it.
- **Unknown is null, never zero.** A time or a sectional that was not recorded is `null` (`None`, `nil`). A finishing order can also arrive some minutes before its times do. Check before doing sums.
- **Names are not unique.** Two dogs can share one, so search by name once and keep the `dog_id`.
- **Dates are the track's own day.** Every start is given in UTC and in the track's local time.
- **Fields are not always six.** Australian races have up to eight runners, and reserves can wear a higher number: `trap` is where the dog started, `rug` is what it wore.
- **Dogs that did not run stay in the race** with a `runner_status` that says so, and no position.
- **Prices.** Starting and exchange prices are included on the plans that carry them.

This is factual race data. It holds no tips or predictions.

## Live results, webhooks and AI assistants

These come with the API itself and need no client library:

- **[WebSocket stream](https://greyhoundapi.com/documentation/websocket)**: results, status changes and card updates as they happen
- **[Webhooks](https://greyhoundapi.com/documentation/webhooks)**: the same events, sent to your own address
- **[MCP server](https://greyhoundapi.com/documentation/mcp-server-claude-chatgpt)**: ask Claude or ChatGPT about the racing directly
- **[OpenAPI file](https://greyhoundapi.com/openapi.json)** and **[Postman collection](https://greyhoundapi.com/postman-collection.json)**: for any other language

## Moving from version 1

Version 2 went from 35 endpoints to 64 and added Ireland. Code written for version 1 works as it did, with one change: `sire_progeny` and `dam_progeny` take a `sire_id` or `dam_id` instead of a name. Find the id with `sires` or `dams`. The Python and Go guides list what else is stricter.

## Help

Questions about the data or your key: [support](https://greyhoundapi.com/support). Something wrong in a client: [open an issue](https://github.com/GreyhoundAPI/sdk/issues). Is the API up: [status](https://greyhoundapi.com/status).

The methods and types are generated from the same list as the documentation, so a new endpoint reaches all four languages together. Each folder has its own tests, which need no key and no network.

[MIT licence](./LICENSE)
