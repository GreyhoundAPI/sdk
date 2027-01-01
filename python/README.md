# greyhoundapi for Python

The official Python client for the **[GreyhoundAPI](https://greyhoundapi.com)**: greyhound racing data for Great Britain, Australia and Ireland.

- **All 80 endpoints**, one method each, with every filter as a named argument
- **Typed**: your editor knows every field of every answer, and a misspelt filter is caught before you run it
- **No dependencies**: standard library only, Python 3.9 or newer
- **Looks after itself**: walks through pages for you, waits out the per-minute limit, and retries a dropped connection

## Install

```sh
pip install greyhoundapi
```

## Get a key

Sign in at **[greyhoundapi.com](https://greyhoundapi.com)** and your free key is waiting in your account. It needs no card and does not run out. It reads yesterday's racing, at every track, so the examples marked "free key" below work straight away. The other plans open today, the full archive and the statistics: see [pricing](https://greyhoundapi.com/pricing).

Keep the key in an environment variable, not in your code:

```sh
export GREYHOUNDAPI_KEY="your key"
```

## Quick start

Yesterday's British winners. This works on a free key.

```python
import os
from greyhoundapi import GreyhoundAPI

gapi = GreyhoundAPI(api_key=os.environ["GREYHOUNDAPI_KEY"])

for race in gapi.results_yesterday(region="GB")["data"]:
    winner = race["result"]["positions"][0]
    print(race["track"]["name"], race["grade"], winner["dog_name"], winner["run_time_s"])
```

## Answers

Every method returns a plain `dict` with two parts:

```python
answer = gapi.race(race_id)
answer["data"]    # the race, dog, track or list you asked for
answer["meta"]    # request_id, data_as_of, and on a list count and next_cursor
```

Any figure that is not known is `None`, so check before doing sums with it. The types are in `greyhoundapi.types`:

```python
from greyhoundapi.types import Race

def winner(race: Race) -> str: ...
```

## Pages

A list answers up to 50 items at a time. `paginate` fetches the rest as you go, one request a page:

```python
for race in gapi.paginate(gapi.races, region="IE", date_from="2026-12-01", date_to="2026-12-07"):
    print(race["race_id"], race["distance_m"])
```

## Worked examples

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

**A race card with each dog's last runs** (Live Plus)

```python
race = next(gapi.paginate(gapi.racecards_upcoming, region="AU", hours=6))

for runner in gapi.race_form(race["race_id"], runs=5)["data"]["runners"]:
    print(runner["trap"], runner["dog_name"], [run["position"] for run in runner["form"]])
```

## Dates and ids

Dates can be text or `datetime.date`. Endpoints that take `ids` accept a list, up to 50 in one request:

```python
gapi.races(ids=[2765720978, 1237493697])
gapi.results(date_from=datetime.date(2026, 12, 1), winner_trap=1)
```

## Errors and limits

```python
from greyhoundapi import GreyhoundAPIError

try:
    gapi.race(999999999)
except GreyhoundAPIError as err:
    print(err.status, err.code, err)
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

At the per-minute limit the client waits and carries on; a used-up quota is raised at once. `gapi.rate_limit` holds the allowance from the last answer. To change the waiting:

```python
GreyhoundAPI(api_key=key, timeout=30, max_retries=2, max_wait=60)   # max_retries=0 never waits
```

## Every method

### Racecards

| Method | What it gives | |
| --- | --- | --- |
| `racecards_today(...)` | Today's cards, with runners |  |
| `racecards_upcoming(...)` | Cards for the hours ahead |  |

### Results

| Method | What it gives | |
| --- | --- | --- |
| `results_today(...)` | Today's results |  |
| `results_yesterday(...)` | Yesterday's results |  |
| `results(...)` | Search results, by dog, trainer, winning trap and more |  |
| `results_breakdown(by, ...)` | Counts across the archive, by trap, track, going, layoff and more |  |
| `latest_results(...)` | Results in the order they arrived |  |
| `leaderboards(...)` | Trainers, owners or dogs ranked by wins, runs or win rate |  |

### Races

| Method | What it gives | |
| --- | --- | --- |
| `races(...)` | Search races by date, track, grade, distance or status |  |
| `race(race_id)` | One race in full |  |
| `race_runners(race_id)` | The runners of one race |  |
| `race_result(race_id)` | Finishing order, times, sectionals and dividends |  |
| `race_status(race_id)` | Scheduled, off, complete, void or abandoned |  |
| `race_changes(race_id, ...)` | Every change to the card and the result |  |
| `race_next_runs(race_id, ...)` | How its dogs have run since |  |
| `race_precedents(race_id, ...)` | Earlier races most like this one | Live Plus |
| `race_field(race_id)` | The field side by side | Live Plus |
| `race_analysis(race_id)` | The figures behind the field, in one answer | Live Plus |
| `race_pace(race_id)` | Early speed of each runner | Live Plus |
| `race_conditions(race_id)` | How runners have done in these conditions | Live Plus |
| `race_form(race_id, ...)` | Recent runs of every runner, in one answer | Live Plus |
| `race_market(race_id)` | Starting and exchange prices |  |
| `race_market_history(race_id, ...)` | Prices through the last three minutes |  |
| `markets(...)` | Current prices for the races about to start |  |
| `changes(...)` | What changed on any race: withdrawals, traps, start times and results |  |
| `events(...)` | Every event of the last 30 days, for a server that was down |  |
| `corrections(...)` | Past races, prices and dog ids that were corrected |  |

### Weather

| Method | What it gives | |
| --- | --- | --- |
| `race_weather(race_id)` | The weather at the track for that race |  |

### Meetings

| Method | What it gives | |
| --- | --- | --- |
| `meetings(...)` | Search meetings |  |
| `meetings_today(...)` | Today's meetings |  |
| `meetings_calendar(...)` | Which tracks raced on which days |  |
| `meeting_analysis(meeting_id)` | A whole meeting, worked through | Live Plus |
| `meeting(meeting_id)` | One meeting and its races |  |

### Dogs

| Method | What it gives | |
| --- | --- | --- |
| `dog_layoff(dog_id)` | How the dog runs after a break | Live Plus |
| `dog_trend(dog_id, ...)` | Whether its times are improving | Live Plus |
| `search_dogs(...)` | Find a dog by name, sire or dam |  |
| `dog(dog_id)` | One dog: breeding, connections and record |  |
| `dog_form(dog_id, ...)` | Every run on record |  |
| `dog_trials(dog_id, ...)` | Its trials |  |
| `dog_entries(dog_id)` | Where it runs next |  |
| `dog_prices(dog_id, ...)` | Its prices, run by run |  |
| `dog_head_to_head(dog_id, rival_id)` | Every time two dogs have met |  |
| `dog_pace(dog_id)` | Its early speed, by track and trip | Live Plus |
| `dog_stats(dog_id, ...)` | Its record, split by trap, track and distance | Live Plus |
| `dog_identity(dog_id)` | Whether one dog is held as two records |  |

### Trainers

| Method | What it gives | |
| --- | --- | --- |
| `search_trainers(name, ...)` | Find a trainer |  |
| `trainer(trainer_id)` | One trainer |  |
| `trainer_runners(trainer_id, ...)` | Runners ahead |  |
| `trainer_results(trainer_id, ...)` | Results |  |
| `trainer_stats(trainer_id, ...)` | Record, month by month and by track | Live Plus |

### Owners

| Method | What it gives | |
| --- | --- | --- |
| `search_owners(name, ...)` | Find an owner |  |
| `owner(owner_id)` | One owner |  |
| `owner_stats(owner_id, ...)` | Record, month by month and by track | Live Plus |

### Tracks

| Method | What it gives | |
| --- | --- | --- |
| `tracks(...)` | Every track |  |
| `track(track_id)` | One track: distances, location and timezone |  |
| `track_races(track_id, ...)` | Races at a track |  |
| `track_stats(track_id)` | Win rate of each trap, and track records |  |
| `track_trap_history(track_id, distance_m)` | Whether a trap wins more or less than it did |  |
| `track_standard_times(track_id, ...)` | A normal time and sectional, by distance and grade |  |
| `track_fastest(track_id, distance_m, ...)` | The fastest runs over one distance, in any period |  |
| `track_weather_effect(track_id, distance_m)` | What rain, wind and temperature do to times |  |

### Breeding

| Method | What it gives | |
| --- | --- | --- |
| `sires(...)` | Sires, ranked or by name |  |
| `sire_stats(sire_id)` | A sire's offspring in figures | Live Plus |
| `sire_progeny(sire_id, ...)` | Its offspring |  |
| `dams(...)` | Dams, ranked or by name |  |
| `dam_stats(dam_id)` | A dam's offspring in figures | Live Plus |
| `dam_progeny(dam_id, ...)` | Its offspring |  |

### Comments and write-ups

| Method | What it gives | |
| --- | --- | --- |
| `race_comments(race_id)` | What was said of each runner, as text and as events | Live Plus |
| `race_writeup(race_id)` | The written preview and report | Live Plus |
| `writeups_upcoming(...)` | Previews of races ahead | Live Plus |
| `writeups_results(...)` | Reports on finished races | Live Plus |
| `comments_vocabulary()` | Every event a comment can carry | Live Plus |

### Platform

| Method | What it gives | |
| --- | --- | --- |
| `status()` | How current the data is, by country |  |
| `coverage(...)` | What was raced and what is held, day by day |  |
| `usage()` | What your key has used |  |
| `archive(...)` | What the archive holds, by track and distance |  |
| `archive_completeness(...)` | How full each field is, by track and year | Every key |
| `reference()` | Codes and what they mean |  |
| `faq(...)` | Answers about keys, plans, limits, errors and the data | Every key |
| `faq_answer(faq_id)` | One answer by its id | Every key |

For anything newer than this version, call the path yourself: `gapi.get("/races", {"region": "GB"})`.

## Moving from version 1

- `sire_progeny` and `dam_progeny` take a `sire_id` or `dam_id`, not a name. Find it with `gapi.sires(name="...")` or `gapi.dams(name="...")`.
- Filters must be real ones: a misspelt argument is now a `TypeError`, not a request.
- `reference()` takes no arguments.

Everything else from version 1 works as it did, `paginate("/races", ...)` included.

## Tests

```sh
python -m unittest discover -s tests
```

## Links

[Documentation](https://greyhoundapi.com/documentation) · [Changelog](https://greyhoundapi.com/documentation/changelog) · [Status](https://greyhoundapi.com/status) · [MIT licence](./LICENSE)
