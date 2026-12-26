<?php

namespace GreyhoundApi;

/**
 * Official PHP client for the GreyhoundAPI: greyhound racing data for Great Britain, Australia and Ireland.
 *
 *   $gapi = new \GreyhoundApi\Client(getenv('GREYHOUNDAPI_KEY'));
 *   foreach ($gapi->resultsYesterday(['region' => 'GB'])['data'] as $race) {
 *       echo $race['track']['name'], ' ', $race['result']['positions'][0]['dog_name'], "\n";
 *   }
 *
 * PHP 7.4 or newer, with ext-curl and ext-json. The methods are generated from the same endpoint list as the
 * documentation: https://greyhoundapi.com/documentation
 */
class Client
{
    const VERSION = '2.1.0';

    /** @var string */
    private $apiKey;
    /** @var string */
    private $baseUrl;
    /** @var float */
    private $timeout;
    /** @var int */
    private $maxRetries;
    /** @var float */
    private $maxWait;
    /** @var array{limit: ?int, remaining: ?int, reset: ?string} */
    private $rateLimit = ['limit' => null, 'remaining' => null, 'reset' => null];

    /**
     * @param string               $apiKey  Your API key.
     * @param array<string, mixed> $options base_url; timeout (seconds, 30); max_retries (2: tries again after a dropped
     *                                      connection, a 5xx answer or the per-minute limit, 0 never waits);
     *                                      max_wait (the longest pause before one retry, in seconds, 60)
     */
    public function __construct(string $apiKey, array $options = [])
    {
        if ($apiKey === '') {
            throw new \InvalidArgumentException('GreyhoundApi\\Client: apiKey is required.');
        }
        $this->apiKey     = $apiKey;
        $this->baseUrl    = rtrim($options['base_url'] ?? 'https://api.greyhoundapi.com/v1', '/');
        $this->timeout    = (float) ($options['timeout'] ?? 30.0);
        $this->maxRetries = max(0, (int) ($options['max_retries'] ?? 2));
        $this->maxWait    = (float) ($options['max_wait'] ?? 60.0);
    }

    /**
     * The per-minute allowance, as the last answer gave it.
     *
     * @return array{limit: ?int, remaining: ?int, reset: ?string}
     */
    public function rateLimit(): array
    {
        return $this->rateLimit;
    }

    // ---- racecards ----

    /**
     * Every greyhound racecard scheduled today in Great Britain and Australia, resolved per track-
     * local calendar day, with runners, traps, grades and start times.
     *
     * GET /racecards/today
     *
     * Filters:
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - grade (string): Filter by composed grade, e.g. A2, S1, D3, OR.
     *   - distance_m (int): Filter by race distance in metres.
     *   - summary (bool): Race name, scheduled time, grade, distance, track and field size, and
     *     nothing else. No runners, no finishing positions, no freshness block. Defaults to false,
     *     which returns the full card. A day of GB, AU and IE racing is well over a thousand runners
     *     and their results; a summary row is about a fifth of the size, which is what you want when
     *     you are listing what is on rather than reading a field.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function racecardsToday(array $params = []): array
    {
        return $this->get('/racecards/today', $params);
    }

    /**
     * A rolling window of the next greyhound races to jump across GB, AU and IE, from the next hour up
     * to the next 48, ordered by scheduled start time.
     *
     * GET /racecards/upcoming
     *
     * Filters:
     *   - hours (int): Window size in hours, 1–48. Defaults to 8, or 48 when dog_id or trainer_id is
     *     sent.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - dog_id (int|string|array): Only cards these dogs are on: one id, or up to 50. Withdrawn dogs
     *     do not count.
     *   - trainer_id (int): Only cards this trainer has a runner on.
     *   - grade (string): Filter by composed grade, e.g. A2, S1, D3, OR.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function racecardsUpcoming(array $params = []): array
    {
        return $this->get('/racecards/upcoming', $params);
    }

    // ---- races ----

    /**
     * Search the full greyhound race archive by date range, region, track, grade, distance, handicap
     * flag and lifecycle status, with cursor pagination.
     *
     * GET /races
     *
     * Filters:
     *   - ids (int|string|array): Fetch a known set in one call, up to 50 ids, dash or comma
     *     separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id
     *     costs one call against your rate limit. If any id has no record the whole request is
     *     refused with 400 invalid_id naming it, rather than quietly returning the rest.
     *   - date_from (string|\DateTimeInterface): Start of the date range, track-local calendar date
     *     (YYYY-MM-DD).
     *   - date_to (string|\DateTimeInterface): End of the date range, track-local calendar date,
     *     inclusive.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - grade (string): Filter by composed grade, e.g. A2, S1, D3, OR.
     *   - distance_m (int): Filter by race distance in metres.
     *   - is_handicap (bool): Restrict to handicap or non-handicap races.
     *   - status (string): Lifecycle filter: scheduled, off, results_pending, complete, void,
     *     abandoned.
     *   - updated_since (string|\DateTimeInterface): Only races whose card, runners or result changed
     *     after this UTC time, oldest change first. Follow meta.next_cursor. Not with page.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function races(array $params = []): array
    {
        return $this->get('/races', $params);
    }

    /**
     * Full detail for one greyhound race: track, grade, distance, going, scheduled and official off-
     * times, lifecycle status, freshness metadata and the complete runner line-up.
     *
     * GET /races/{race_id}
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function race($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId));
    }

    /**
     * Just the runners for one race: trap draws, dogs, breeding, trainers, owners, weights, and
     * positions, times and prices once the result is in.
     *
     * GET /races/{race_id}/runners
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceRunners($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/runners');
    }

    // ---- weather ----

    /**
     * Temperature, wind, gusts and rain at the track for the hour the race went off, with the rain and
     * wind in the hours before it.
     *
     * GET /races/{race_id}/weather
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceWeather($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/weather');
    }

    // ---- comments ----

    /**
     * How each runner ran, as structured events and a one-line summary, or for Australian racing the
     * view before the off. Live Plus plan.
     *
     * GET /races/{race_id}/comments
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceComments($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/comments');
    }

    /**
     * A written preview and report for one race, with a line on every runner, written from the
     * records. Live Plus plan.
     *
     * GET /races/{race_id}/writeup
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceWriteup($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/writeup');
    }

    /**
     * Previews for the races about to run, written from the field and its form before the off, over
     * the next 1 to 48 hours. Live Plus plan.
     *
     * GET /writeups/upcoming
     *
     * Filters:
     *   - hours (int): Window size in hours, 1 to 48. Defaults to 24.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function writeupsUpcoming(array $params = []): array
    {
        return $this->get('/writeups/upcoming', $params);
    }

    /**
     * Full write-ups for races already run, with the preview, the report and a line on every runner,
     * over the last hours or for one date. Live Plus plan.
     *
     * GET /writeups/results
     *
     * Filters:
     *   - hours (int): Window size in hours, 1 to 168. Defaults to 24. Not with date.
     *   - date (string|\DateTimeInterface): Every race run on this date (YYYY-MM-DD), instead of a
     *     window of hours.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function writeupsResults(array $params = []): array
    {
        return $this->get('/writeups/results', $params);
    }

    /**
     * Every event, place, verdict and trait the comments endpoint can return, with its wording. Live
     * Plus plan.
     *
     * GET /comments/vocabulary
     *
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function commentsVocabulary(): array
    {
        return $this->get('/comments/vocabulary');
    }

    // ---- races ----

    /**
     * The result view of a race: finishing order, starting prices, sectionals, run times, beaten
     * distances, dividends and the exact off and receipt times.
     *
     * GET /races/{race_id}/result
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceResult($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/result');
    }

    /**
     * The lifecycle and freshness record of a race: current status, official off delay, when results
     * arrived and how far behind the scheduled start they were.
     *
     * GET /races/{race_id}/status
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceStatus($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/status');
    }

    /**
     * Every change to a race's card or its result, oldest first: withdrawals, reserves, new runners,
     * changed traps, redrawn cards and corrected results. They stay readable after the race.
     *
     * GET /races/{race_id}/changes
     *
     * Filters:
     *   - since (string|\DateTimeInterface): Only changes seen after this UTC time. Use at of the last
     *     change you have.
     *
     * @param int|string $raceId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceChanges($raceId, array $params = []): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/changes', $params);
    }

    /**
     * How the finishers of one race have run since: the next three runs of each, how many won next time
     * out, and how that compares with what is usual for the grade.
     *
     * GET /races/{race_id}/next-runs
     *
     * Filters:
     *   - as_of (string|\DateTimeInterface): Count only runs that went off before this UTC time, in the
     *     runs and in the comparison. Must be later than the race. Defaults to now.
     *
     * @param int|string $raceId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceNextRuns($raceId, array $params = []): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/next-runs', $params);
    }

    // ---- dogs ----

    /**
     * How a greyhound has run after different lengths of time off, shown beside how greyhounds
     * generally run after the same break, because most dogs race weekly and have very few runs after a
     * long one. Live Plus plan.
     *
     * GET /dogs/{dog_id}/layoff
     *
     * @param int|string $dogId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogLayoff($dogId): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/layoff');
    }

    /**
     * Whether a greyhound is running quicker or slower over its recent races, each run measured
     * against par for that track and distance, and the change reported beside the dog's own run-to-run
     * variation so you can tell a trend from noise. Live Plus plan.
     *
     * GET /dogs/{dog_id}/trend
     *
     * Filters:
     *   - track_id (int): Only runs at this track.
     *   - distance_m (int): Only runs over this distance.
     *   - window (int): How many recent runs to read, 4 to 40. Defaults to 12.
     *
     * @param int|string $dogId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogTrend($dogId, array $params = []): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/trend', $params);
    }

    // ---- races ----

    /**
     * Races from the archive that ran under matching conditions at this track and distance, with what
     * actually happened in them, and an explicit list of what each one matched on and where it
     * differs. Live Plus plan.
     *
     * GET /races/{race_id}/precedents
     *
     * Filters:
     *   - limit (int): How many precedents to return, 1 to 50. Defaults to 20.
     *
     * @param int|string $raceId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function racePrecedents($raceId, array $params = []): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/precedents', $params);
    }

    /**
     * The whole field in one call: record here, grade record, layoff and the draw, per runner. Live
     * Plus plan.
     *
     * GET /races/{race_id}/field
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceField($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/field');
    }

    /**
     * Conditions and measured early pace for one race in a single request, joined per runner, the trap
     * record at this track and distance, typical winning times, field experience, and each runner's
     * early split with the sample behind it. Live Plus plan.
     *
     * GET /races/{race_id}/analysis
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceAnalysis($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/analysis');
    }

    /**
     * Each runner's measured early split from past runs at this track over this exact distance, with
     * the number of runs behind every figure and the runners we have no data for named rather than
     * omitted. Live Plus plan.
     *
     * GET /races/{race_id}/pace
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function racePace($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/pace');
    }

    /**
     * The context one race runs in: how each trap has performed at this track over this exact
     * distance, what a winning time looks like here, and how experienced the field is, every figure
     * with the sample it is drawn from. Live Plus plan.
     *
     * GET /races/{race_id}/conditions
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceConditions($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/conditions');
    }

    /**
     * The full race card with every runner's recent form attached, the race and its dogs' form lines
     * in a single call instead of one request per runner. Live Plus plan.
     *
     * GET /races/{race_id}/form
     *
     * Filters:
     *   - runs (int): Form lines per runner, most recent first. Default 6, maximum 12.
     *
     * @param int|string $raceId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceForm($raceId, array $params = []): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/form', $params);
    }

    /**
     * Factual market data for a race: each runner's starting price plus the best Betfair back and lay
     * prices captured seconds before the off, with the exchange selection id and the time they were
     * taken.
     *
     * GET /races/{race_id}/market
     *
     * @param int|string $raceId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceMarket($raceId): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/market');
    }

    /**
     * Each runner's back and lay price through the last three minutes before the off, in time order,
     * each with how many seconds before the off it was read.
     *
     * GET /races/{race_id}/market/history
     *
     * Filters:
     *   - seconds_before_off (int): Only the last price at or before this many seconds before the off,
     *     0 to 3600. Not with from, to or cursor.
     *   - dog_id (int): Only this dog.
     *   - from (string|\DateTimeInterface): Readings at or after this UTC time.
     *   - to (string|\DateTimeInterface): Readings at or before this UTC time.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Readings per page, 1 to 50. Every runner is read at the same moment, so 50 means
     *     up to 50 prices per dog.
     *
     * @param int|string $raceId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function raceMarketHistory($raceId, array $params = []): array
    {
        return $this->get('/races/' . self::enc($raceId) . '/market/history', $params);
    }

    /**
     * The current back and lay price of every runner in the races about to start, soonest first.
     * Withdrawn dogs are left out, and prices are null before the market opens.
     *
     * GET /markets
     *
     * Filters:
     *   - minutes_to_off (int): Races that start within this many minutes, 1 to 60. Defaults to 5 when
     *     no ids are sent.
     *   - ids (int|string|array): Races to read, up to 50 ids, dash or comma separated. Each id costs
     *     one call against your rate limit. If any id has no record the whole request is refused with
     *     400 invalid_id.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - changed_since (string|\DateTimeInterface): Only races with a newer price than this UTC time.
     *     Send meta.last_update of your last answer. The last ten seconds are read again, so a race can
     *     repeat.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function markets(array $params = []): array
    {
        return $this->get('/markets', $params);
    }

    // ---- results ----

    /**
     * Every greyhound race completed today across GB, AU and IE, most recent first, with finishing
     * order, prices, times and dividends.
     *
     * GET /results/today
     *
     * Filters:
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function resultsToday(array $params = []): array
    {
        return $this->get('/results/today', $params);
    }

    /**
     * Every greyhound race completed yesterday across GB, AU and IE, most recent first, with finishing
     * order, prices, times and dividends.
     *
     * GET /results/yesterday
     *
     * Filters:
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function resultsYesterday(array $params = []): array
    {
        return $this->get('/results/yesterday', $params);
    }

    /**
     * Search historical greyhound results across the whole archive by date range, region, track,
     * grade, distance, dog, trainer or owner.
     *
     * GET /results
     *
     * Filters:
     *   - ids (int|string|array): Fetch a known set in one call, up to 50 ids, dash or comma
     *     separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id
     *     costs one call against your rate limit. If any id has no record the whole request is
     *     refused with 400 invalid_id naming it, rather than quietly returning the rest.
     *   - date_from (string|\DateTimeInterface): Start of the date range, track-local calendar date
     *     (YYYY-MM-DD).
     *   - date_to (string|\DateTimeInterface): End of the date range, track-local calendar date,
     *     inclusive.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - grade (string): Filter by composed grade, e.g. A2, S1, D3, OR.
     *   - distance_m (int): Filter by race distance in metres.
     *   - dog_id (int): Restrict to one dog's races.
     *   - trainer_id (int): Restrict to one trainer's runners.
     *   - owner_id (int): Restrict to one owner's runners.
     *   - winner_trap (int): Only races won from this trap, 1 to 8. A dead heat counts if either
     *     winner ran from it.
     *   - winner_sp_min (float): Only races whose winner started at this decimal price or longer,
     *     e.g. 4 for 3/1 and bigger.
     *   - winner_sp_max (float): Only races whose winner started at this decimal price or shorter,
     *     e.g. 2 for evens or odds-on.
     *   - going (string): The going, by band: fast (a going figure of +20 or higher), slightly_fast,
     *     standard (no allowance), slightly_slow or slow (-20 or lower). Great Britain only: no going
     *     is published for Australian or Irish races, so this filter finds none of them.
     *   - winner_comment (string): Live Plus. Only races whose winner's comment carries this event,
     *     a name from the comment vocabulary: an in-running event for Great Britain and Ireland
     *     (e.g. slow_start, crowded, led_throughout), or a pre-race verdict or trait for Australia
     *     (e.g. strong_chance, early_speed). One call reads up to 4,000 races, so a page can hold
     *     fewer than limit while older races remain: follow meta.next_cursor until it is null.
     *     meta.comment_scan says how far each call read.
     *   - comment_place (string): Live Plus. With an in-running winner_comment, only where it
     *     happened at this place, e.g. bend_1, run_in, back_straight.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function results(array $params = []): array
    {
        return $this->get('/results', $params);
    }

    /**
     * Count every completed race one way, by winning trap, the winner's price, going, favourite,
     * month, track, distance or grade, with the share each group holds.
     *
     * GET /results/breakdown
     *
     * Filters:
     *   - by (string, needed): How to group the races: trap (the winning trap), price (the winner's
     *     starting price, in six bands), going, favourite (won or beaten), month, track, distance,
     *     grade (the grade family) or runners (the field size). Four more count runners instead of
     *     races: time_of_day (morning, afternoon or evening on the track's clock), layoff (days
     *     since the dog's previous run), sex, last_run (won or beaten last time), runner_price (the
     *     runner's own starting price, in the six bands) and month_of_year (every January together,
     *     and so on); each row then gives ran, won, win_pct, the runners' fair share even_pct, and
     *     the return at starting price.
     *   - span (string): 30 for the last 30 days, 365 for the last 12 months, all (the default) for
     *     every race on record.
     *   - month_from (string): A custom range in place of span: the first month to count, YYYY-MM.
     *     Counts go by whole month. Not with by=track.
     *   - month_to (string): The last month to count, YYYY-MM; this month when left out.
     *   - with_months (bool): true adds meta.months: the races in each month at this place (and
     *     grade), for drawing a date picker.
     *   - region (string): GB, AU or IE. Needed unless a track_id is given, which sets the region
     *     itself.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - distance_m (int): Filter by race distance in metres.
     *   - going (string): Count only races run in this going band.
     *   - runners (int): Count only races with this many runners, 3 to 8; 3 counts races of three or
     *     fewer. meta.fields lists the field sizes the races cover.
     *   - grade (string): Count only races in this grade family: the letters of the race grade, so A
     *     counts A1 to A12, OR open races, HP, D and S their grades in Britain; G, M or MX in
     *     Australia. meta.grades lists the families the races cover.
     *   - winner_trap (int): Look for races won from this trap, 1 to 8: each row gains hits and
     *     hit_pct.
     *   - winner_price (string): Look for races whose winner started in this price band.
     *   - favourite (bool): true to look for races the starting-price favourite won, false for races
     *     it lost. In a runner question, true counts only the runners that started favourite.
     *   - time_of_day (string): Count only runners in races run at this time on the track's own
     *     clock: morning before 1pm, afternoon 1pm to 6pm, evening from 6pm. Makes it a runner
     *     question.
     *   - layoff (string): Count only runners this many days after their previous run. Makes it a
     *     runner question.
     *   - sex (string): Count only dogs or only bitches. Ireland records sex from 2026. Makes it a
     *     runner question.
     *   - last_run (string): Count only runners that won, or were beaten, in their previous run
     *     (none: no run before on record). Makes it a runner question.
     *   - runner_price (string): Count only runners that started at this price, whether they won or
     *     not: with it, the return answers what £1 on every such runner brought back. Makes it a
     *     runner question.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function resultsBreakdown(array $params): array
    {
        return $this->get('/results/breakdown', $params);
    }

    /**
     * Results ordered by the moment they reached the pipeline, the polling companion to the WebSocket
     * stream, with a since cursor for gapless catch-up.
     *
     * GET /results/latest
     *
     * Filters:
     *   - since (string|\DateTimeInterface): Return results received after this UTC instant. Use
     *     freshness.results_received of the newest result you have. More than one page may have
     *     arrived since then: follow meta.next_cursor.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function latestResults(array $params = []): array
    {
        return $this->get('/results/latest', $params);
    }

    // ---- meetings ----

    /**
     * Find greyhound meetings by track-local date, region and track, each with a summary of the races
     * staged at the fixture.
     *
     * GET /meetings
     *
     * Filters:
     *   - date (string|\DateTimeInterface): Track-local calendar date (YYYY-MM-DD).
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function meetings(array $params = []): array
    {
        return $this->get('/meetings', $params);
    }

    /**
     * Today's greyhound fixtures across GB, AU and IE, each meeting with its full race list, resolved
     * per track-local calendar day.
     *
     * GET /meetings/today
     *
     * Filters:
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function meetingsToday(array $params = []): array
    {
        return $this->get('/meetings/today', $params);
    }

    /**
     * Which tracks raced on which days: one row per track per day with the number of meetings and
     * races on each. Coverage as data, in a single call instead of one per day.
     *
     * GET /meetings/calendar
     *
     * Filters:
     *   - date_from (string|\DateTimeInterface): Start of the date range, track-local calendar date
     *     (YYYY-MM-DD).
     *   - date_to (string|\DateTimeInterface): End of the date range, track-local calendar date,
     *     inclusive.
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - track_id (int): Filter to a single track. Track IDs come from List tracks.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function meetingsCalendar(array $params = []): array
    {
        return $this->get('/meetings/calendar', $params);
    }

    /**
     * A whole card as one unit: how fast the track actually ran, measured against the average winning
     * time for each distance, and whether the published going agreed with it. Live Plus plan.
     *
     * GET /meetings/{meeting_id}/analysis
     *
     * @param int|string $meetingId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function meetingAnalysis($meetingId): array
    {
        return $this->get('/meetings/' . self::enc($meetingId) . '/analysis');
    }

    /**
     * One meeting in full: the track, the track-local date and every race staged at the fixture with
     * grade, distance, start time and status.
     *
     * GET /meetings/{meeting_id}
     *
     * @param int|string $meetingId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function meeting($meetingId): array
    {
        return $this->get('/meetings/' . self::enc($meetingId));
    }

    // ---- dogs ----

    /**
     * Find greyhounds by name, sire, dam or sex, the entry point for dog IDs used across the form,
     * entries, prices and head-to-head endpoints.
     *
     * GET /dogs/search
     *
     * Filters:
     *   - ids (int|string|array): Fetch a known set in one call, up to 50 ids, dash or comma
     *     separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id
     *     costs one call against your rate limit. If any id has no record the whole request is
     *     refused with 400 invalid_id naming it, rather than quietly returning the rest.
     *   - name (string): Name to match. Prefix and close-match lookups both work.
     *   - sire (string): Filter by sire name.
     *   - dam (string): Filter by dam name.
     *   - sex (string): d (dog) or b (bitch).
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function searchDogs(array $params = []): array
    {
        return $this->get('/dogs/search', $params);
    }

    /**
     * A greyhound's full profile: identity, colour, breeding, seasonality and career statistics
     * including per-grade record and days since last run.
     *
     * GET /dogs/{dog_id}
     *
     * @param int|string $dogId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dog($dogId): array
    {
        return $this->get('/dogs/' . self::enc($dogId));
    }

    /**
     * A greyhound's complete race-by-race history, newest first: track, grade, distance, trap,
     * position, price, sectional, run time and weight.
     *
     * GET /dogs/{dog_id}/form
     *
     * Filters:
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param int|string $dogId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogForm($dogId, array $params = []): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/form', $params);
    }

    /**
     * A greyhound's trial runs, newest first: track, trial grade (T1 to T4), distance, going, trap,
     * position, times and weight. Great Britain.
     *
     * GET /dogs/{dog_id}/trials
     *
     * Filters:
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param int|string $dogId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogTrials($dogId, array $params = []): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/trials', $params);
    }

    /**
     * A greyhound's declared upcoming runs: race, track, grade, distance, trap draw and track-local
     * start time.
     *
     * GET /dogs/{dog_id}/entries
     *
     * @param int|string $dogId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogEntries($dogId): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/entries');
    }

    /**
     * Every historical run for a greyhound with its starting price and the Betfair back and lay prices
     * taken just before the off, factual market data across the dog's whole career.
     *
     * GET /dogs/{dog_id}/prices
     *
     * Filters:
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param int|string $dogId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogPrices($dogId, array $params = []): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/prices', $params);
    }

    /**
     * Compare two greyhounds directly: shared races, who finished ahead and how often, plus each dog's
     * career record, the factual rivalry view.
     *
     * GET /dogs/{dog_id}/head-to-head/{rival_id}
     *
     * @param int|string $dogId
     * @param int|string $rivalId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogHeadToHead($dogId, $rivalId): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/head-to-head/' . self::enc($rivalId));
    }

    /**
     * How a greyhound RUNS a race rather than how fast: its average rank at the first bend, its
     * average finish, and the gap between them. Positive means it passes runners, negative means it
     * comes back to the field. Rebuilt nightly from every timed run. Live Plus plan.
     *
     * GET /dogs/{dog_id}/pace
     *
     * @param int|string $dogId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogPace($dogId): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/pace');
    }

    /**
     * Career splits for one greyhound: strike rate by distance, trap, track, grade, going and trainer,
     * with best and average winning times in each, what tends to happen, rather than what happened.
     * Narrow every split to one track and distance with track_id and distance_m. Live Plus plan.
     *
     * GET /dogs/{dog_id}/stats
     *
     * Filters:
     *   - track_id (int): Restrict every split to this track. Combine with distance_m to ask "at
     *     this track, over this trip".
     *   - distance_m (int): Restrict every split to this distance.
     *
     * @param int|string $dogId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dogStats($dogId, array $params = []): array
    {
        return $this->get('/dogs/' . self::enc($dogId) . '/stats', $params);
    }

    // ---- trainers ----

    /**
     * Find greyhound trainers by name and get the trainer IDs used across the profile, runners and
     * results endpoints.
     *
     * GET /trainers/search
     *
     * Filters:
     *   - name (string, needed): Trainer name or part of it.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function searchTrainers(array $params): array
    {
        return $this->get('/trainers/search', $params);
    }

    /**
     * A trainer's profile with factual aggregates: runners and wins over the last 12 months, strike
     * rate and the per-track breakdown.
     *
     * GET /trainers/{trainer_id}
     *
     * @param int|string $trainerId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function trainer($trainerId): array
    {
        return $this->get('/trainers/' . self::enc($trainerId));
    }

    /**
     * Every upcoming declared runner for a trainer across GB, AU and IE, with race, trap, grade,
     * distance and track-local start time.
     *
     * GET /trainers/{trainer_id}/runners
     *
     * Filters:
     *   - region (string): Filter by region code: GB, AU or IE.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param int|string $trainerId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function trainerRunners($trainerId, array $params = []): array
    {
        return $this->get('/trainers/' . self::enc($trainerId) . '/runners', $params);
    }

    /**
     * A trainer's historical results, newest first: every runner with race, position, price and time,
     * filterable by date range.
     *
     * GET /trainers/{trainer_id}/results
     *
     * Filters:
     *   - date_from (string|\DateTimeInterface): Start of the date range, track-local calendar date
     *     (YYYY-MM-DD).
     *   - date_to (string|\DateTimeInterface): End of the date range, track-local calendar date,
     *     inclusive.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param int|string $trainerId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function trainerResults($trainerId, array $params = []): array
    {
        return $this->get('/trainers/' . self::enc($trainerId) . '/results', $params);
    }

    /**
     * Strike rate for one trainer split by track, distance, trap and grade over a rolling window,
     * answering how a yard performs AT A GIVEN TRACK, which a flat results list cannot. Live Plus
     * plan.
     *
     * GET /trainers/{trainer_id}/stats
     *
     * Filters:
     *   - months (int): Rolling window in months. Default 12, maximum 60.
     *   - track_id (int): Restrict every split to one track.
     *
     * @param int|string $trainerId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function trainerStats($trainerId, array $params = []): array
    {
        return $this->get('/trainers/' . self::enc($trainerId) . '/stats', $params);
    }

    // ---- owners ----

    /**
     * Find greyhound owners and syndicates by name, the entry point for owner IDs used on the owner
     * profile endpoint.
     *
     * GET /owners/search
     *
     * Filters:
     *   - name (string, needed): Owner or syndicate name, or part of it.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function searchOwners(array $params): array
    {
        return $this->get('/owners/search', $params);
    }

    /**
     * An owner or syndicate in full: registered greyhounds, upcoming entries and the results achieved
     * under the ownership.
     *
     * GET /owners/{owner_id}
     *
     * @param int|string $ownerId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function owner($ownerId): array
    {
        return $this->get('/owners/' . self::enc($ownerId));
    }

    /**
     * Strike rate for one ownership by track, distance, trap and grade, and by trainer, the question
     * only an owner can answer: which yards is this ownership actually winning with. Live Plus plan.
     *
     * GET /owners/{owner_id}/stats
     *
     * Filters:
     *   - months (int): Rolling window in months. Default 12, maximum 60.
     *   - track_id (int): Restrict every split to one track.
     *
     * @param int|string $ownerId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function ownerStats($ownerId, array $params = []): array
    {
        return $this->get('/owners/' . self::enc($ownerId) . '/stats', $params);
    }

    // ---- tracks ----

    /**
     * Every GB, AU and IE greyhound track that has raced in the last two weeks (courses currently
     * running, not the all-time roster) with its region, IANA timezone, active flag, coordinates, the
     * distances raced there and the grades it has actually carded in the last four weeks.
     *
     * GET /tracks
     *
     * Filters:
     *   - ids (int|string|array): Fetch a known set in one call, up to 50 ids, dash or comma
     *     separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id
     *     costs one call against your rate limit. If any id has no record the whole request is
     *     refused with 400 invalid_id naming it, rather than quietly returning the rest.
     *   - region (string): Filter by region code: GB, AU or IE.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function tracks(array $params = []): array
    {
        return $this->get('/tracks', $params);
    }

    /**
     * One track's record: name, region, timezone, coordinates, active status, every distance raced
     * there and the grades carded in the last four weeks.
     *
     * GET /tracks/{track_id}
     *
     * @param int|string $trackId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function track($trackId): array
    {
        return $this->get('/tracks/' . self::enc($trackId));
    }

    /**
     * Racecards and results at one track, filterable by track-local date range and lifecycle status.
     *
     * GET /tracks/{track_id}/races
     *
     * Filters:
     *   - date_from (string|\DateTimeInterface): Start of the date range, track-local calendar date
     *     (YYYY-MM-DD).
     *   - date_to (string|\DateTimeInterface): End of the date range, track-local calendar date,
     *     inclusive.
     *   - status (string): Lifecycle filter, as on Search races.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *   - page (int): Page number (1-based), a simpler alternative to cursor. When set, the response
     *     also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and
     *     meta.prev_page. The first page carries these even without page. Prefer cursor for long
     *     lists; use page for browsing or date-filtered queries.
     *
     * @param int|string $trackId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function trackRaces($trackId, array $params = []): array
    {
        return $this->get('/tracks/' . self::enc($trackId) . '/races', $params);
    }

    /**
     * Descriptive statistics for a track: trap-by-trap win counts and percentages per distance, and
     * the track record at each distance, recomputed nightly from results.
     *
     * GET /tracks/{track_id}/stats
     *
     * @param int|string $trackId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function trackStats($trackId): array
    {
        return $this->get('/tracks/' . self::enc($trackId) . '/stats');
    }

    /**
     * Whether a trap wins more or less than it did: each trap's wins over the last 90 days beside the
     * year before, at one distance, with the last twelve months one by one.
     *
     * GET /tracks/{track_id}/trap-history
     *
     * Filters:
     *   - distance_m (int, required): Race distance in metres. A distance not raced at the track is a
     *     404, which lists those that are.
     *
     * @param int|string $trackId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function trackTrapHistory($trackId, array $params): array
    {
        return $this->get('/tracks/' . self::enc($trackId) . '/trap-history', $params);
    }

    // ---- breeding ----

    /**
     * Every sire we hold figures for, searchable by name and sortable by runs, strike rate, wins
     * against the market, early pace or debut wins. Great Britain and Ireland.
     *
     * GET /sires
     *
     * Filters:
     *   - name (string): Part of the sire's name, two characters or more. Case, spacing and a
     *     country suffix are ignored.
     *   - sort (string): What to sort by, highest first: runs (the default), offspring,
     *     active_offspring, wins, win_pct, place_pct, actual_vs_expected, early_pace_pct,
     *     debut_win_pct or last_run. name sorts A to Z. A sire whose figure could not be measured
     *     sorts last.
     *   - min_runs (int): Only sires whose offspring have at least this many runs. Defaults to 100;
     *     0 lists everyone.
     *   - active (bool): true for sires with offspring that have raced in the last 90 days.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function sires(array $params = []): array
    {
        return $this->get('/sires', $params);
    }

    /**
     * How a sire's offspring run: strike rate, wins against the market, early pace and debut wins,
     * whole and split by region, distance, trap, age and track. Live Plus plan.
     *
     * GET /sires/{sire_id}/stats
     *
     * @param int|string $sireId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function sireStats($sireId): array
    {
        return $this->get('/sires/' . self::enc($sireId) . '/stats');
    }

    /**
     * Every recorded offspring of a sire with each dog's career aggregates, the pedigree view for
     * greyhound breeding research.
     *
     * GET /sires/{sire_id}/progeny
     *
     * Filters:
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param int|string $sireId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function sireProgeny($sireId, array $params = []): array
    {
        return $this->get('/sires/' . self::enc($sireId) . '/progeny', $params);
    }

    /**
     * Every dam we hold figures for, searchable by name and sortable by runs, strike rate, wins
     * against the market, early pace or debut wins. Great Britain and Ireland.
     *
     * GET /dams
     *
     * Filters:
     *   - name (string): Part of the dam's name, two characters or more. Case, spacing and a country
     *     suffix are ignored.
     *   - sort (string): What to sort by, highest first: runs (the default), offspring,
     *     active_offspring, wins, win_pct, place_pct, actual_vs_expected, early_pace_pct,
     *     debut_win_pct or last_run. name sorts A to Z. A dam whose figure could not be measured
     *     sorts last.
     *   - min_runs (int): Only dams whose offspring have at least this many runs. Defaults to 100; 0
     *     lists everyone.
     *   - active (bool): true for dams with offspring that have raced in the last 90 days.
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function dams(array $params = []): array
    {
        return $this->get('/dams', $params);
    }

    /**
     * How a dam's offspring run: strike rate, wins against the market, early pace and debut wins,
     * whole and split by region, distance, trap, age and track. Live Plus plan.
     *
     * GET /dams/{dam_id}/stats
     *
     * @param int|string $damId
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function damStats($damId): array
    {
        return $this->get('/dams/' . self::enc($damId) . '/stats');
    }

    /**
     * Every recorded offspring of a dam with each dog's career aggregates, mirroring the sire progeny
     * endpoint.
     *
     * GET /dams/{dam_id}/progeny
     *
     * Filters:
     *   - cursor (string): Opaque pagination cursor from the previous response's meta.next_cursor.
     *   - limit (int): Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
     *
     * @param int|string $damId
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function damProgeny($damId, array $params = []): array
    {
        return $this->get('/dams/' . self::enc($damId) . '/progeny', $params);
    }

    // ---- platform ----

    /**
     * Live health of the data pipeline: last sync per region, races currently awaiting results, and
     * 24-hour delay statistics, the same numbers shown on the public status page.
     *
     * GET /status
     *
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function status(): array
    {
        return $this->get('/status');
    }

    /**
     * Every track and day: races carded, run, resulted and abandoned, checked against Betfair's own
     * market list for anything we never received. On every key.
     *
     * GET /coverage
     *
     * Filters:
     *   - date (string|\DateTimeInterface): The day, as a UTC date, which is the racing day in every
     *     country we carry. Defaults to today. The ledger runs from 1 December 2022 to tomorrow.
     *   - region (string): GB, IE or AU. Omit for all three.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function coverage(array $params = []): array
    {
        return $this->get('/coverage', $params);
    }

    /**
     * Your own API key's consumption: requests today and this billing month, your plan's limits, and
     * when each window resets.
     *
     * GET /usage
     *
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function usage(): array
    {
        return $this->get('/usage');
    }

    /**
     * The size of the dataset, counted rather than claimed: how many dogs, trainers, owners and tracks
     * exist, how many runs and meetings, how many pace profiles and trap tables have been built, and
     * races by track and distance with the earliest and latest date and how many carry starting
     * prices, exchange prices and sectionals.
     *
     * GET /archive
     *
     * Filters:
     *   - region (string): GB, AU or IE. Omit for every region.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function archive(array $params = []): array
    {
        return $this->get('/archive', $params);
    }

    /**
     * Decode tables for the whole API: race grades, regions and timezones, going descriptions and
     * runner statuses.
     *
     * GET /reference
     *
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function reference(): array
    {
        return $this->get('/reference');
    }

    // ---- requests ----

    /**
     * Call any path, for something this version has no method for.
     *
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     */
    public function get(string $path, array $params = []): array
    {
        return $this->request('GET', $path, $params);
    }

    /**
     * @param array<string, mixed> $params
     * @return array{meta: array<string, mixed>, data: array<mixed>}
     * @throws ApiException
     */
    public function request(string $method, string $path, array $params = []): array
    {
        $clean = [];
        foreach ($params as $name => $value) {
            if ($value === null || $value === '') {
                continue;
            }
            $clean[$name] = self::param((string) $name, $value);
        }
        $url = $this->baseUrl . $path . ($clean ? '?' . http_build_query($clean, '', '&', PHP_QUERY_RFC3986) : '');
        for ($attempt = 0; ; $attempt++) {
            try {
                return $this->once($method, $url);
            } catch (ApiException $e) {
                $pause = $this->pause($e, $attempt);
                if ($pause === null) {
                    throw $e;
                }
                usleep((int) round($pause * 1000000));
            }
        }
    }

    /**
     * Every item of a list, fetching the next page only when it is needed.
     *
     *   foreach ($gapi->paginate([$gapi, 'races'], ['region' => 'GB']) as $race) { ... }
     *   foreach ($gapi->paginate(function ($p) use ($gapi, $dogId) { return $gapi->dogForm($dogId, $p); }) as $run) { ... }
     *
     * @param callable|string      $method A list method, or a path such as '/races'.
     * @param array<string, mixed> $params
     * @return \Generator<int, array<string, mixed>>
     */
    public function paginate($method, array $params = []): \Generator
    {
        $cursor = $params['cursor'] ?? null;
        $n = 0;
        while (true) {
            $ask = $cursor === null ? $params : ['cursor' => $cursor] + $params;
            $page = is_string($method) && $method !== '' && $method[0] === '/' ? $this->get($method, $ask) : $method($ask);
            $data = $page['data'] ?? [];
            if (!is_array($data) || ($data !== [] && !array_key_exists(0, $data))) {
                throw new \InvalidArgumentException('paginate needs a list endpoint');
            }
            foreach ($data as $item) {
                yield $n++ => $item;
            }
            $next = $page['meta']['next_cursor'] ?? null;
            if (!$next || $next === $cursor) {
                return;
            }
            $cursor = $next;
        }
    }

    private function pause(ApiException $e, int $attempt): ?float
    {
        if ($attempt >= $this->maxRetries) {
            return null;
        }
        if ($e->status === 429) {
            if ($e->code === 'quota_exceeded') {
                return null;
            }
            $pause = isset($e->details['retry_after']) ? (float) $e->details['retry_after'] : 60.5 - fmod(microtime(true), 60);
        } elseif ($e->code === 'network_error' || $e->status >= 500) {
            $pause = 0.5 * 2 ** $attempt;
        } else {
            return null;
        }
        return $pause <= $this->maxWait ? $pause : null;
    }

    /** @return array{meta: array<string, mixed>, data: array<mixed>} */
    private function once(string $method, string $url): array
    {
        $head = [];
        $ch = curl_init();
        curl_setopt_array($ch, [
            CURLOPT_URL            => $url,
            CURLOPT_CUSTOMREQUEST  => $method,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_CONNECTTIMEOUT => 10,
            CURLOPT_TIMEOUT_MS     => (int) ceil($this->timeout * 1000),
            CURLOPT_ENCODING       => '',
            CURLOPT_USERAGENT      => 'greyhoundapi-php/' . self::VERSION,
            CURLOPT_HTTPHEADER     => ['X-API-Key: ' . $this->apiKey, 'Accept: application/json'],
            CURLOPT_HEADERFUNCTION => static function ($ch, string $line) use (&$head): int {
                $p = explode(':', $line, 2);
                if (count($p) === 2) {
                    $head[strtolower(trim($p[0]))] = trim($p[1]);
                }
                return strlen($line);
            },
        ]);
        $raw    = curl_exec($ch);
        $status = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        $failed = curl_errno($ch) !== 0 ? curl_error($ch) : null;
        unset($ch);
        if ($failed !== null) {
            throw new ApiException('Request failed: ' . $failed, null, 'network_error');
        }
        if (isset($head['x-ratelimit-limit'])) {
            $this->rateLimit = [
                'limit'     => (int) $head['x-ratelimit-limit'],
                'remaining' => isset($head['x-ratelimit-remaining']) ? (int) $head['x-ratelimit-remaining'] : null,
                'reset'     => $head['x-ratelimit-reset'] ?? null,
            ];
        }
        $body = json_decode((string) $raw, true);
        if ($status < 200 || $status >= 300) {
            $err = is_array($body) && is_array($body['error'] ?? null) ? $body['error'] : [];
            if (isset($head['retry-after']) && is_numeric($head['retry-after'])) {
                $err['retry_after'] = (float) $head['retry-after'];
            }
            throw new ApiException(
                (string) ($err['message'] ?? 'HTTP ' . $status),
                $status,
                $err['code'] ?? null,
                (is_array($body) ? $body['meta']['request_id'] ?? null : null) ?? $head['x-request-id'] ?? null,
                $err
            );
        }
        if (!is_array($body)) {
            throw new ApiException('The answer was not JSON.', $status, 'bad_response');
        }
        return $body;
    }

    /** @param mixed $value */
    private static function param(string $name, $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return implode('-', $value);
        }
        if ($value instanceof \DateTimeInterface) {
            return $name === 'since' ? gmdate('Y-m-d\TH:i:s\Z', $value->getTimestamp()) : $value->format('Y-m-d');
        }
        return (string) $value;
    }

    /** @param int|string $value */
    private static function enc($value): string
    {
        return rawurlencode((string) $value);
    }
}
