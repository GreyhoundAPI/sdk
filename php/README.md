# greyhoundapi/sdk for PHP

The official PHP client for the **[GreyhoundAPI](https://greyhoundapi.com)**: greyhound racing data for Great Britain, Ireland and Australia.

- **All 80 endpoints**, one method each, with every filter explained in the method's own comment
- **No dependencies**: PHP 7.4 or newer with curl and json, which almost every server has
- **Works with or without Composer**: it is two files
- **Looks after itself**: walks through pages, waits out the per-minute limit, and retries a dropped connection

## Install

With Composer:

```sh
composer require greyhoundapi/sdk
```

Without it, copy the `src` folder into your project and load both files:

```text
require 'greyhoundapi/ApiException.php';
require 'greyhoundapi/Client.php';
```

## Get a key

Sign in at **[greyhoundapi.com](https://greyhoundapi.com)** and your free key is waiting in your account. It needs no card and does not run out. It reads yesterday's racing, at every track, so the examples marked "free key" below work straight away. The other plans open today, the full archive and the statistics: see [pricing](https://greyhoundapi.com/pricing).

Keep the key in an environment variable, not in your code:

```sh
export GREYHOUNDAPI_KEY="your key"
```

## Quick start

Yesterday's British winners. This works on a free key.

```php
<?php
require 'vendor/autoload.php';

$gapi = new \GreyhoundApi\Client(getenv('GREYHOUNDAPI_KEY'));

foreach ($gapi->resultsYesterday(['region' => 'GB'])['data'] as $race) {
    $winner = $race['result']['positions'][0];
    echo $race['track']['name'], ' ', $race['grade'], ' ', $winner['dog_name'], ' ', $winner['run_time_s'], "\n";
}
```

## Answers

Every method returns an array with two parts. `data` is the race, dog, track or list you asked for. `meta` has the `request_id`, `data_as_of`, and on a list `count` and `next_cursor`. Any figure that is not known is `null`, so check before doing sums with it.

## Pages

A list gives up to 50 items at a time. `paginate` fetches the rest as you go, one call a page:

```php
$week = ['region' => 'IE', 'date_from' => '2026-12-01', 'date_to' => '2026-12-07'];

foreach ($gapi->paginate([$gapi, 'races'], $week) as $race) {
    echo $race['race_id'], ' ', $race['distance_m'], "\n";
}
```

## Worked examples

**Trap win rates at a track, over the whole archive**

```php
$tracks  = array_column($gapi->tracks(['region' => 'GB'])['data'], 'track_id', 'name');
$answer  = $gapi->resultsBreakdown(['by' => 'trap', 'track_id' => $tracks['Romford'], 'distance_m' => 400]);

echo $answer['meta']['races'], " races\n";
foreach ($answer['data'] as $row) {
    echo $row['label'], ' ', $row['races'], ' ', $row['share_pct'], "%\n";
}
```

**Every run of a dog, however many pages that takes**

```php
$dog  = $gapi->searchDogs(['name' => 'Romeo Command'])['data'][0];
$form = function ($page) use ($gapi, $dog) { return $gapi->dogForm($dog['dog_id'], $page); };

foreach ($gapi->paginate($form) as $run) {
    echo $run['date_local'], ' ', $run['track'], ' ', $run['distance_m'], ' ', $run['position'], ' ', $run['run_time_s'], "\n";
}
```

**Keep your own results up to date**

```php
$newest = '2026-12-24T09:00:00Z';   // the last one you stored

foreach ($gapi->paginate([$gapi, 'latestResults'], ['since' => $newest]) as $race) {
    save($race);                    // your own function
    $newest = max($newest, $race['freshness']['results_received']);
}
```

**A race card with each dog's last runs** (Live Plus)

```php
$card = $gapi->racecardsUpcoming(['region' => 'AU', 'hours' => 6, 'limit' => 1])['data'][0];

foreach ($gapi->raceForm($card['race_id'], ['runs' => 5])['data']['runners'] as $runner) {
    echo $runner['trap'], ' ', $runner['dog_name'], ' ', implode('-', array_column($runner['form'], 'position')), "\n";
}
```

## Dates and ids

Dates can be text or any `DateTime`. Endpoints that take `ids` accept a list, up to 50 in one request:

```php
$gapi->races(['ids' => [2765720978, 1237493697]]);
$gapi->results(['date_from' => new DateTimeImmutable('2026-12-01'), 'winner_trap' => 1]);
```

## Errors and limits

```php
try {
    $gapi->race(999999999);
} catch (\GreyhoundApi\ApiException $e) {
    echo $e->status, ' ', $e->code, ' ', $e->getMessage(), ' ', $e->requestId, "\n";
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

`$gapi->rateLimit()` gives the per-minute allowance from the last answer. Inside a web page you may not want to wait for the next minute, so turn that off:

```php
$gapi = new \GreyhoundApi\Client(getenv('GREYHOUNDAPI_KEY'), ['timeout' => 10, 'max_retries' => 0]);
```

## Every method

### Racecards

| Method | What it gives | |
| --- | --- | --- |
| `racecardsToday($params = [])` | Today's cards, with runners |  |
| `racecardsUpcoming($params = [])` | Cards for the hours ahead |  |

### Results

| Method | What it gives | |
| --- | --- | --- |
| `resultsToday($params = [])` | Today's results |  |
| `resultsYesterday($params = [])` | Yesterday's results |  |
| `results($params = [])` | Search results, by dog, trainer, winning trap and more |  |
| `resultsBreakdown($params)` | Counts across the archive, by trap, track, going, layoff and more |  |
| `latestResults($params = [])` | Results in the order they arrived |  |
| `leaderboards($params)` | Trainers, owners or dogs ranked by wins, runs or win rate |  |

### Races

| Method | What it gives | |
| --- | --- | --- |
| `races($params = [])` | Search races by date, track, grade, distance or status |  |
| `race($raceId)` | One race in full |  |
| `raceRunners($raceId)` | The runners of one race |  |
| `raceResult($raceId)` | Finishing order, times, sectionals and dividends |  |
| `raceStatus($raceId)` | Scheduled, off, complete, void or abandoned |  |
| `raceChanges($raceId, $params)` | Every change to the card and the result |  |
| `raceNextRuns($raceId, $params)` | How its dogs have run since |  |
| `racePrecedents($raceId, $params = [])` | Earlier races most like this one | Live Plus |
| `raceField($raceId)` | The field side by side | Live Plus |
| `raceAnalysis($raceId)` | The figures behind the field, in one answer | Live Plus |
| `racePace($raceId)` | Early speed of each runner | Live Plus |
| `raceConditions($raceId)` | How runners have done in these conditions | Live Plus |
| `raceForm($raceId, $params = [])` | Recent runs of every runner, in one answer | Live Plus |
| `raceMarket($raceId)` | Starting and exchange prices |  |
| `raceMarketHistory($raceId, $params)` | Prices through the last three minutes |  |
| `markets($params)` | Current prices for the races about to start |  |
| `changes($params)` | What changed on any race: withdrawals, traps, start times and results |  |
| `events($params)` | Every event of the last 30 days, for a server that was down |  |
| `corrections($params)` | Past races, prices and dog ids that were corrected |  |

### Weather

| Method | What it gives | |
| --- | --- | --- |
| `raceWeather($raceId)` | The weather at the track for that race |  |

### Meetings

| Method | What it gives | |
| --- | --- | --- |
| `meetings($params = [])` | Search meetings |  |
| `meetingsToday($params = [])` | Today's meetings |  |
| `meetingsCalendar($params = [])` | Which tracks raced on which days |  |
| `meetingAnalysis($meetingId)` | A whole meeting, worked through | Live Plus |
| `meeting($meetingId)` | One meeting and its races |  |

### Dogs

| Method | What it gives | |
| --- | --- | --- |
| `dogLayoff($dogId)` | How the dog runs after a break | Live Plus |
| `dogTrend($dogId, $params = [])` | Whether its times are improving | Live Plus |
| `searchDogs($params = [])` | Find a dog by name, sire or dam |  |
| `dog($dogId)` | One dog: breeding, connections and record |  |
| `dogForm($dogId, $params = [])` | Every run on record |  |
| `dogTrials($dogId, $params = [])` | Its trials |  |
| `dogEntries($dogId)` | Where it runs next |  |
| `dogPrices($dogId, $params = [])` | Its prices, run by run |  |
| `dogHeadToHead($dogId, $rivalId)` | Every time two dogs have met |  |
| `dogPace($dogId)` | Its early speed, by track and trip | Live Plus |
| `dogStats($dogId, $params = [])` | Its record, split by trap, track and distance | Live Plus |
| `dogIdentity($dogId)` | Whether one dog is held as two records |  |

### Trainers

| Method | What it gives | |
| --- | --- | --- |
| `searchTrainers($params)` | Find a trainer |  |
| `trainer($trainerId)` | One trainer |  |
| `trainerRunners($trainerId, $params = [])` | Runners ahead |  |
| `trainerResults($trainerId, $params = [])` | Results |  |
| `trainerStats($trainerId, $params = [])` | Record, month by month and by track | Live Plus |

### Owners

| Method | What it gives | |
| --- | --- | --- |
| `searchOwners($params)` | Find an owner |  |
| `owner($ownerId)` | One owner |  |
| `ownerStats($ownerId, $params = [])` | Record, month by month and by track | Live Plus |

### Tracks

| Method | What it gives | |
| --- | --- | --- |
| `tracks($params = [])` | Every track |  |
| `track($trackId)` | One track: distances, location and timezone |  |
| `trackRaces($trackId, $params = [])` | Races at a track |  |
| `trackStats($trackId)` | Win rate of each trap, and track records |  |
| `trackTrapHistory($trackId, $params)` | Whether a trap wins more or less than it did |  |
| `trackStandardTimes($trackId, $params)` | A normal time and sectional, by distance and grade |  |
| `trackFastest($trackId, $params)` | The fastest runs over one distance, in any period |  |
| `trackWeatherEffect($trackId, $params)` | What rain, wind and temperature do to times |  |

### Breeding

| Method | What it gives | |
| --- | --- | --- |
| `sires($params = [])` | Sires, ranked or by name |  |
| `sireStats($sireId)` | A sire's offspring in figures | Live Plus |
| `sireProgeny($sireId, $params = [])` | Its offspring |  |
| `dams($params = [])` | Dams, ranked or by name |  |
| `damStats($damId)` | A dam's offspring in figures | Live Plus |
| `damProgeny($damId, $params = [])` | Its offspring |  |

### Comments and write-ups

| Method | What it gives | |
| --- | --- | --- |
| `raceComments($raceId)` | What was said of each runner, as text and as events | Live Plus |
| `raceWriteup($raceId)` | The written preview and report | Live Plus |
| `writeupsUpcoming($params = [])` | Previews of races ahead | Live Plus |
| `writeupsResults($params = [])` | Reports on finished races | Live Plus |
| `commentsVocabulary()` | Every event a comment can carry | Live Plus |

### Platform

| Method | What it gives | |
| --- | --- | --- |
| `status()` | How current the data is, by country |  |
| `coverage($params = [])` | What was raced and what is held, day by day |  |
| `usage()` | What your key has used |  |
| `archive($params = [])` | What the archive holds, by track and distance |  |
| `archiveCompleteness($params)` | How full each field is, by track and year | Every key |
| `reference()` | Codes and what they mean |  |
| `faq($params)` | Answers about keys, plans, limits, errors and the data | Every key |
| `faqAnswer($faqId)` | One answer by its id | Every key |

For anything newer than this version, call the path yourself: `$gapi->get('/races', ['region' => 'GB'])`.

## Moving from version 1

`sireProgeny` and `damProgeny` take a `sire_id` or `dam_id`, not a name. Find it with `$gapi->sires(['name' => '...'])` or `$gapi->dams(['name' => '...'])`. Everything else works as it did, `paginate('/races', ...)` included.

## Tests

```sh
php tests/run.php
```

## Links

[Documentation](https://greyhoundapi.com/documentation) · [Changelog](https://greyhoundapi.com/documentation/changelog) · [Status](https://greyhoundapi.com/status) · [MIT licence](./LICENSE)
