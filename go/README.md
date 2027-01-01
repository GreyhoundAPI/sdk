# greyhoundapi for Go

The official Go client for the **[GreyhoundAPI](https://greyhoundapi.com)**: greyhound racing data for Great Britain, Ireland and Australia.

- **All 80 endpoints**, one method each
- **A struct for every answer**, and `Decode` to fill it
- **Standard library only**, Go 1.18 or newer, safe for many goroutines at once
- **Looks after itself**: walks through pages, waits out the per-minute limit, retries a dropped connection, and stops when your context does

## Install

```sh
go get github.com/GreyhoundAPI/sdk/go@main
```

## Get a key

Sign in at **[greyhoundapi.com](https://greyhoundapi.com)** and your free key is waiting in your account. It needs no card and does not run out. It reads yesterday's racing, at every track, so the examples marked "free key" below work straight away. The other plans open today, the full archive and the statistics: see [pricing](https://greyhoundapi.com/pricing).

Keep the key in an environment variable, not in your code:

```sh
export GREYHOUNDAPI_KEY="your key"
```

## Quick start

Yesterday's British winners. This works on a free key.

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

## Answers and types

Every method returns an `Envelope`: `Meta`, the raw `Data`, and the `RateLimit` that came with it. `Decode` turns the data into a type, and each method's comment names the one to use:

```go
dog, err := greyhoundapi.Decode[greyhoundapi.Dog](gapi.Dog(2352160700))
```

A field is a pointer because any figure can be unknown, and nil is not the same as zero. `greyhoundapi.Value(p)` reads one safely, giving zero when it is nil. You can also decode into a struct of your own with only the fields you need.

## Pages

A list gives up to 50 items at a time. `Each` fetches the rest as you go, one call a page. Return an error from your function to stop early:

```go
err := greyhoundapi.Each(gapi, "/races", greyhoundapi.Params{"region": "IE", "date_from": "2026-12-01", "date_to": "2026-12-07"},
	func(race greyhoundapi.Race) error {
		fmt.Println(*race.RaceID, greyhoundapi.Value(race.DistanceM))
		return nil
	})
```

## Worked examples

**Trap win rates at a track, over the whole archive**

```go
tracks, err := greyhoundapi.Decode[[]greyhoundapi.Track](gapi.Tracks(greyhoundapi.Params{"region": "GB"}))
if err != nil {
	log.Fatal(err)
}
for _, track := range tracks {
	if *track.Name != "Romford" {
		continue
	}
	rows, err := greyhoundapi.Decode[[]greyhoundapi.BreakdownRow](gapi.ResultsBreakdown(greyhoundapi.Params{
		"by": "trap", "track_id": *track.TrackID, "distance_m": 400}))
	if err != nil {
		log.Fatal(err)
	}
	for _, row := range rows {
		fmt.Println(*row.Label, greyhoundapi.Value(row.Races), greyhoundapi.Value(row.SharePct))
	}
}
```

**Every run of a dog, however many pages that takes**

```go
dogs, err := greyhoundapi.Decode[[]greyhoundapi.Dog](gapi.SearchDogs(greyhoundapi.Params{"name": "Romeo Command"}))
if err != nil || len(dogs) == 0 {
	log.Fatal("not found: ", err)
}
err = greyhoundapi.Each(gapi, fmt.Sprintf("/dogs/%d/form", *dogs[0].DogID), nil, func(run greyhoundapi.DogRun) error {
	fmt.Println(*run.DateLocal, *run.Track, greyhoundapi.Value(run.Position), greyhoundapi.Value(run.RunTimeS))
	return nil
})
```

**Keep your own results up to date**

```go
newest := "2026-12-24T09:00:00Z" // the last one you stored

err := greyhoundapi.Each(gapi, "/results/latest", greyhoundapi.Params{"since": newest}, func(race greyhoundapi.Race) error {
	if at := greyhoundapi.Value(race.Freshness.ResultsReceived); at > newest {
		newest = at
	}
	return save(race) // your own function
})
```

**A race card with each dog's last runs** (Live Plus)

```go
cards, err := greyhoundapi.Decode[[]greyhoundapi.Race](gapi.RacecardsUpcoming(greyhoundapi.Params{"region": "AU", "hours": 6, "limit": 1}))
if err != nil || len(cards) == 0 {
	log.Fatal("no card: ", err)
}
race, err := greyhoundapi.Decode[greyhoundapi.RaceForm](gapi.RaceForm(*cards[0].RaceID, greyhoundapi.Params{"runs": 5}))
if err != nil {
	log.Fatal(err)
}
for _, runner := range race.Runners {
	fmt.Println(greyhoundapi.Value(runner.Trap), *runner.DogName, len(runner.Form), "runs")
}
```

## Dates, ids and context

A date is text such as `"2026-12-24"`. `since` also takes a `time.Time`. `ids` takes a slice, up to 50 in one request:

```go
env, err := gapi.Races(greyhoundapi.Params{"ids": []int64{2765720978, 1237493697}})
```

`gapi.WithContext(ctx)` gives a client whose requests, and waits, end with that context.

## Errors and limits

```go
_, err := gapi.Race(999999999)

var apiErr *greyhoundapi.Error
if errors.As(err, &apiErr) {
	fmt.Println(apiErr.Status, apiErr.Code, apiErr.Message, apiErr.RequestID)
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

`env.RateLimit` holds the per-minute allowance. To change the waiting, set `gapi.MaxRetries` (0 never waits), `gapi.MaxWait` or `gapi.HTTP` before the first call.

## Every method

An id can be a number or text. `params` is a `greyhoundapi.Params`, or nil.

### Racecards

| Method | What it gives | |
| --- | --- | --- |
| `RacecardsToday(params)` | Today's cards, with runners |  |
| `RacecardsUpcoming(params)` | Cards for the hours ahead |  |

### Results

| Method | What it gives | |
| --- | --- | --- |
| `ResultsToday(params)` | Today's results |  |
| `ResultsYesterday(params)` | Yesterday's results |  |
| `Results(params)` | Search results, by dog, trainer, winning trap and more |  |
| `ResultsBreakdown(params)` | Counts across the archive, by trap, track, going, layoff and more |  |
| `LatestResults(params)` | Results in the order they arrived |  |
| `Leaderboards(params)` | Trainers, owners or dogs ranked by wins, runs or win rate |  |

### Races

| Method | What it gives | |
| --- | --- | --- |
| `Races(params)` | Search races by date, track, grade, distance or status |  |
| `Race(raceId)` | One race in full |  |
| `RaceRunners(raceId)` | The runners of one race |  |
| `RaceResult(raceId)` | Finishing order, times, sectionals and dividends |  |
| `RaceStatus(raceId)` | Scheduled, off, complete, void or abandoned |  |
| `RaceChanges(raceId, params)` | Every change to the card and the result |  |
| `RaceNextRuns(raceId, params)` | How its dogs have run since |  |
| `RacePrecedents(raceId, params)` | Earlier races most like this one | Live Plus |
| `RaceField(raceId)` | The field side by side | Live Plus |
| `RaceAnalysis(raceId)` | The figures behind the field, in one answer | Live Plus |
| `RacePace(raceId)` | Early speed of each runner | Live Plus |
| `RaceConditions(raceId)` | How runners have done in these conditions | Live Plus |
| `RaceForm(raceId, params)` | Recent runs of every runner, in one answer | Live Plus |
| `RaceMarket(raceId)` | Starting and exchange prices |  |
| `RaceMarketHistory(raceId, params)` | Prices through the last three minutes |  |
| `Markets(params)` | Current prices for the races about to start |  |
| `Changes(params)` | What changed on any race: withdrawals, traps, start times and results |  |
| `Events(params)` | Every event of the last 30 days, for a server that was down |  |
| `Corrections(params)` | Past races, prices and dog ids that were corrected |  |

### Weather

| Method | What it gives | |
| --- | --- | --- |
| `RaceWeather(raceId)` | The weather at the track for that race |  |

### Meetings

| Method | What it gives | |
| --- | --- | --- |
| `Meetings(params)` | Search meetings |  |
| `MeetingsToday(params)` | Today's meetings |  |
| `MeetingsCalendar(params)` | Which tracks raced on which days |  |
| `MeetingAnalysis(meetingId)` | A whole meeting, worked through | Live Plus |
| `Meeting(meetingId)` | One meeting and its races |  |

### Dogs

| Method | What it gives | |
| --- | --- | --- |
| `DogLayoff(dogId)` | How the dog runs after a break | Live Plus |
| `DogTrend(dogId, params)` | Whether its times are improving | Live Plus |
| `SearchDogs(params)` | Find a dog by name, sire or dam |  |
| `Dog(dogId)` | One dog: breeding, connections and record |  |
| `DogForm(dogId, params)` | Every run on record |  |
| `DogTrials(dogId, params)` | Its trials |  |
| `DogEntries(dogId)` | Where it runs next |  |
| `DogPrices(dogId, params)` | Its prices, run by run |  |
| `DogHeadToHead(dogId, rivalId)` | Every time two dogs have met |  |
| `DogPace(dogId)` | Its early speed, by track and trip | Live Plus |
| `DogStats(dogId, params)` | Its record, split by trap, track and distance | Live Plus |
| `DogIdentity(dogID)` | Whether one dog is held as two records |  |

### Trainers

| Method | What it gives | |
| --- | --- | --- |
| `SearchTrainers(params)` | Find a trainer |  |
| `Trainer(trainerId)` | One trainer |  |
| `TrainerRunners(trainerId, params)` | Runners ahead |  |
| `TrainerResults(trainerId, params)` | Results |  |
| `TrainerStats(trainerId, params)` | Record, month by month and by track | Live Plus |

### Owners

| Method | What it gives | |
| --- | --- | --- |
| `SearchOwners(params)` | Find an owner |  |
| `Owner(ownerId)` | One owner |  |
| `OwnerStats(ownerId, params)` | Record, month by month and by track | Live Plus |

### Tracks

| Method | What it gives | |
| --- | --- | --- |
| `Tracks(params)` | Every track |  |
| `Track(trackId)` | One track: distances, location and timezone |  |
| `TrackRaces(trackId, params)` | Races at a track |  |
| `TrackStats(trackId)` | Win rate of each trap, and track records |  |
| `TrackTrapHistory(trackId, params)` | Whether a trap wins more or less than it did |  |
| `TrackStandardTimes(trackID, params)` | A normal time and sectional, by distance and grade |  |
| `TrackFastest(trackID, params)` | The fastest runs over one distance, in any period |  |
| `TrackWeatherEffect(trackID, params)` | What rain, wind and temperature do to times |  |

### Breeding

| Method | What it gives | |
| --- | --- | --- |
| `Sires(params)` | Sires, ranked or by name |  |
| `SireStats(sireId)` | A sire's offspring in figures | Live Plus |
| `SireProgeny(sireId, params)` | Its offspring |  |
| `Dams(params)` | Dams, ranked or by name |  |
| `DamStats(damId)` | A dam's offspring in figures | Live Plus |
| `DamProgeny(damId, params)` | Its offspring |  |

### Comments and write-ups

| Method | What it gives | |
| --- | --- | --- |
| `RaceComments(raceId)` | What was said of each runner, as text and as events | Live Plus |
| `RaceWriteup(raceId)` | The written preview and report | Live Plus |
| `WriteupsUpcoming(params)` | Previews of races ahead | Live Plus |
| `WriteupsResults(params)` | Reports on finished races | Live Plus |
| `CommentsVocabulary()` | Every event a comment can carry | Live Plus |

### Platform

| Method | What it gives | |
| --- | --- | --- |
| `Status()` | How current the data is, by country |  |
| `Coverage(params)` | What was raced and what is held, day by day |  |
| `Usage()` | What your key has used |  |
| `Archive(params)` | What the archive holds, by track and distance |  |
| `ArchiveCompleteness(params)` | How full each field is, by track and year | Every key |
| `Reference()` | Codes and what they mean |  |
| `FAQ(params)` | Answers about keys, plans, limits, errors and the data | Every key |
| `FAQAnswer(faqID)` | One answer by its id | Every key |

For anything newer than this version, call the path yourself: `gapi.Do("GET", "/races", greyhoundapi.Params{"region": "GB"})`.

## Moving from version 1

- Import `github.com/GreyhoundAPI/sdk/go`.
- `SireProgeny` and `DamProgeny` take a `sire_id` or `dam_id`, not a name. Find it with `gapi.Sires` or `gapi.Dams`.
- `RaceRunners`, `Reference` and the other methods whose endpoint has no filters no longer take `Params`.
- `Paginate` returns an error on an endpoint that is not a list, where it used to do nothing.

## Tests

```sh
go test ./...
```

## Links

[Documentation](https://greyhoundapi.com/documentation) · [Changelog](https://greyhoundapi.com/documentation/changelog) · [Status](https://greyhoundapi.com/status) · [MIT licence](./LICENSE)
