package greyhoundapi

// ---- racecards ----

// RacecardsToday: every greyhound racecard scheduled today in Great Britain and Australia,
// resolved per track-local calendar day, with runners, traps, grades and start times.
//
// Filters: region, track_id, grade, distance_m, summary, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) RacecardsToday(p Params) (*Envelope, error) {
	return c.Do("GET", "/racecards/today", p)
}

// RacecardsUpcoming: A rolling window of the next greyhound races to jump across GB, AU and IE,
// from the next hour up to the next 48, ordered by scheduled start time.
//
// Filters: hours, dog_id, trainer_id, region, track_id, grade, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) RacecardsUpcoming(p Params) (*Envelope, error) {
	return c.Do("GET", "/racecards/upcoming", p)
}

// ---- races ----

// Races: search the full greyhound race archive by date range, region, track, grade, distance,
// handicap flag and lifecycle status, with cursor pagination.
//
// Filters: ids, date_from, date_to, region, track_id, grade, distance_m, is_handicap, status,
// updated_since, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) Races(p Params) (*Envelope, error) {
	return c.Do("GET", "/races", p)
}

// Race: full detail for one greyhound race: track, grade, distance, going, scheduled and official
// off-times, lifecycle status, freshness metadata and the complete runner line-up.
//
// Decode into Race.
func (c *Client) Race(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID), nil)
}

// RaceRunners: just the runners for one race: trap draws, dogs, breeding, trainers, owners,
// weights, and positions, times and prices once the result is in.
//
// Decode into []Runner.
func (c *Client) RaceRunners(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/runners", nil)
}

// ---- weather ----

// RaceWeather: temperature, wind, gusts and rain at the track for the hour the race went off, with
// the rain and wind in the hours before it.
//
// Decode into RaceWeather.
func (c *Client) RaceWeather(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/weather", nil)
}

// ---- comments ----

// RaceComments: how each runner ran, as structured events and a one-line summary, or for
// Australian racing the view before the off.
//
// Decode into RaceComments. Live Plus plan.
func (c *Client) RaceComments(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/comments", nil)
}

// RaceWriteup: A written preview and report for one race, with a line on every runner, written
// from the records.
//
// Decode into RaceWriteupDetail. Live Plus plan.
func (c *Client) RaceWriteup(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/writeup", nil)
}

// WriteupsUpcoming: previews for the races about to run, written from the field and its form
// before the off, over the next 1 to 48 hours.
//
// Filters: hours, region, cursor, limit.
//
// Decode into []RaceWriteup. Live Plus plan.
func (c *Client) WriteupsUpcoming(p Params) (*Envelope, error) {
	return c.Do("GET", "/writeups/upcoming", p)
}

// WriteupsResults: full write-ups for races already run, with the preview, the report and a line
// on every runner, over the last hours or for one date.
//
// Filters: hours, date, region, cursor, limit.
//
// Decode into []RaceWriteup. Live Plus plan.
func (c *Client) WriteupsResults(p Params) (*Envelope, error) {
	return c.Do("GET", "/writeups/results", p)
}

// CommentsVocabulary: every event, place, verdict and trait the comments endpoint can return, with
// its wording.
//
// Decode into CommentsVocabulary. Live Plus plan.
func (c *Client) CommentsVocabulary() (*Envelope, error) {
	return c.Do("GET", "/comments/vocabulary", nil)
}

// ---- races ----

// RaceResult: the result view of a race: finishing order, starting prices, sectionals, run times,
// beaten distances, dividends and the exact off and receipt times.
//
// Decode into Race.
func (c *Client) RaceResult(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/result", nil)
}

// RaceStatus: the lifecycle and freshness record of a race: current status, official off delay,
// when results arrived and how far behind the scheduled start they were.
//
// Decode into RaceStatus.
func (c *Client) RaceStatus(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/status", nil)
}

// RaceChanges: every change to a race's card or its result, oldest first: withdrawals, reserves,
// new runners, changed traps, redrawn cards and corrected results. They stay readable after the
// race.
//
// Filters: since.
//
// Decode into []RaceChange.
func (c *Client) RaceChanges(raceID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/changes", p)
}

// RaceNextRuns: how the finishers of one race have run since: the next three runs of each, how many
// won next time out, and how that compares with what is usual for the grade.
//
// Filters: as_of.
//
// Decode into RaceNextRuns.
func (c *Client) RaceNextRuns(raceID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/next-runs", p)
}

// ---- dogs ----

// DogLayoff: how a greyhound has run after different lengths of time off, shown beside how
// greyhounds generally run after the same break, because most dogs race weekly and have very few
// runs after a long one.
//
// Decode into DogLayoff. Live Plus plan.
func (c *Client) DogLayoff(dogID interface{}) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/layoff", nil)
}

// DogTrend: whether a greyhound is running quicker or slower over its recent races, each run
// measured against par for that track and distance, and the change reported beside the dog's own
// run-to-run variation so you can tell a trend from noise.
//
// Filters: track_id, distance_m, window.
//
// Decode into DogTrend. Live Plus plan.
func (c *Client) DogTrend(dogID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/trend", p)
}

// ---- races ----

// RacePrecedents: races from the archive that ran under matching conditions at this track and
// distance, with what actually happened in them, and an explicit list of what each one matched on
// and where it differs.
//
// Filters: limit.
//
// Decode into RacePrecedents. Live Plus plan.
func (c *Client) RacePrecedents(raceID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/precedents", p)
}

// RaceField: the whole field in one call: record here, grade record, layoff and the draw, per
// runner.
//
// Filters: as_of. They may be left out.
//
// Decode into RaceField. Live Plus plan.
func (c *Client) RaceField(raceID interface{}, p ...Params) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/field", first(p))
}

// RaceAnalysis: conditions and measured early pace for one race in a single request, joined per
// runner, the trap record at this track and distance, typical winning times, field experience, and
// each runner's early split with the sample behind it.
//
// Decode into RaceAnalysis. Live Plus plan.
func (c *Client) RaceAnalysis(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/analysis", nil)
}

// RacePace: each runner's measured early split from past runs at this track over this exact
// distance, with the number of runs behind every figure and the runners we have no data for named
// rather than omitted.
//
// Decode into RacePace. Live Plus plan.
func (c *Client) RacePace(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/pace", nil)
}

// RaceConditions: the context one race runs in: how each trap has performed at this track over
// this exact distance, what a winning time looks like here, and how experienced the field is,
// every figure with the sample it is drawn from.
//
// Decode into RaceConditions. Live Plus plan.
func (c *Client) RaceConditions(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/conditions", nil)
}

// RaceForm: the full race card with every runner's recent form attached, the race and its dogs'
// form lines in a single call instead of one request per runner.
//
// Filters: runs.
//
// Decode into RaceForm. Live Plus plan.
func (c *Client) RaceForm(raceID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/form", p)
}

// RaceMarket: factual market data for a race: each runner's starting price plus the best exchange
// back and lay prices captured seconds before the off, with the exchange selection id and the time
// they were taken.
//
// Decode into RaceMarket.
func (c *Client) RaceMarket(raceID interface{}) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/market", nil)
}

// RaceMarketHistory: each runner's back and lay price through the last three minutes before the
// off, in time order, each with how many seconds before the off it was read.
//
// Filters: seconds_before_off, dog_id, from, to, cursor, limit.
//
// Decode into RaceMarketHistory.
func (c *Client) RaceMarketHistory(raceID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/races/"+esc(raceID)+"/market/history", p)
}

// Markets: the current back and lay price of every runner in the races about to start, soonest
// first. Withdrawn dogs are left out, and prices are null before the market opens.
//
// Filters: minutes_to_off, ids, region, changed_since, cursor, limit.
//
// Decode into []CurrentMarket.
func (c *Client) Markets(p Params) (*Envelope, error) {
	return c.Do("GET", "/markets", p)
}

// Changes: what changed on any race, in one list, oldest first: dogs withdrawn, reserves given a
// run, new traps, new start times and corrected results, each with its race, track and start time.
//
// Filters: since, type, region, track_id, dog_id, trainer_id, cursor, limit.
//
// Decode into []AnyChange.
func (c *Client) Changes(p Params) (*Envelope, error) {
	return c.Do("GET", "/changes", p)
}

// Events: every status change, result and card change that was sent on the stream and to webhooks
// in the last 30 days, oldest first, each with its event id, so a server that was down can read
// what it missed.
//
// Filters: since, event, region, track_id, race_id, cursor, limit.
//
// Decode into []Event.
func (c *Client) Events(p Params) (*Envelope, error) {
	return c.Do("GET", "/events", p)
}

// Corrections: which past races, prices and dog ids have been corrected since a time you give, such
// as your last import: the race or dog, the fields that changed, when and why, oldest first.
//
// Filters: since, region, track_id, type, field, cursor, limit.
//
// Decode into []Correction.
func (c *Client) Corrections(p Params) (*Envelope, error) {
	return c.Do("GET", "/corrections", p)
}

// ---- results ----

// ResultsToday: every greyhound race completed today across GB, AU and IE, most recent first, with
// finishing order, prices, times and dividends.
//
// Filters: region, track_id, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) ResultsToday(p Params) (*Envelope, error) {
	return c.Do("GET", "/results/today", p)
}

// ResultsYesterday: every greyhound race completed yesterday across GB, AU and IE, most recent
// first, with finishing order, prices, times and dividends.
//
// Filters: region, track_id, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) ResultsYesterday(p Params) (*Envelope, error) {
	return c.Do("GET", "/results/yesterday", p)
}

// Results: search historical greyhound results across the whole archive by date range, region,
// track, grade, distance, dog, trainer or owner.
//
// Filters: ids, date_from, date_to, region, track_id, grade, distance_m, dog_id, trainer_id,
// owner_id, winner_trap, winner_sp_min, winner_sp_max, going, winner_comment, comment_place,
// is_handicap, include, sort, order, price_at_seconds_before_off, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) Results(p Params) (*Envelope, error) {
	return c.Do("GET", "/results", p)
}

// ResultsBreakdown: count every completed race one way, by winning trap, the winner's price,
// going, favourite, month, track, distance or grade, with the share each group holds.
//
// Filters: by (needed), span, month_from, month_to, with_months, region, track_id, distance_m,
// going, runners, grade, winner_trap, winner_price, favourite, time_of_day, layoff, sex, last_run,
// runner_price.
//
// Decode into []BreakdownRow.
func (c *Client) ResultsBreakdown(p Params) (*Envelope, error) {
	return c.Do("GET", "/results/breakdown", p)
}

// LatestResults: results ordered by the moment they reached the pipeline, the polling companion to
// the WebSocket stream, with a since cursor for gapless catch-up.
//
// Filters: since, region, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) LatestResults(p Params) (*Envelope, error) {
	return c.Do("GET", "/results/latest", p)
}

// Leaderboards: trainers, owners or dogs ranked by wins, runs or win rate over any period of up to
// a year, by country, track, distance or grade.
//
// Filters: entity, sort, date_from, date_to, region, track_id, distance_m, grade, min_runs, cursor,
// limit.
//
// Decode into []LeaderboardRow.
func (c *Client) Leaderboards(p Params) (*Envelope, error) {
	return c.Do("GET", "/leaderboards", p)
}

// ---- meetings ----

// Meetings: find greyhound meetings by track-local date, region and track, each with a summary of
// the races staged at the fixture.
//
// Filters: date, region, track_id, cursor, limit.
//
// Decode into []Meeting.
func (c *Client) Meetings(p Params) (*Envelope, error) {
	return c.Do("GET", "/meetings", p)
}

// MeetingsToday: today's greyhound fixtures across GB, AU and IE, each meeting with its full race
// list, resolved per track-local calendar day.
//
// Filters: region, cursor, limit.
//
// Decode into []Meeting.
func (c *Client) MeetingsToday(p Params) (*Envelope, error) {
	return c.Do("GET", "/meetings/today", p)
}

// MeetingsCalendar: which tracks raced on which days: one row per track per day with the number of
// meetings and races on each. Coverage as data, in a single call instead of one per day.
//
// Filters: date_from, date_to, region, track_id, limit.
//
// Decode into []CalendarDay.
func (c *Client) MeetingsCalendar(p Params) (*Envelope, error) {
	return c.Do("GET", "/meetings/calendar", p)
}

// MeetingAnalysis: A whole card as one unit: how fast the track actually ran, measured against the
// average winning time for each distance, and whether the published going agreed with it.
//
// Decode into MeetingAnalysis. Live Plus plan.
func (c *Client) MeetingAnalysis(meetingID interface{}) (*Envelope, error) {
	return c.Do("GET", "/meetings/"+esc(meetingID)+"/analysis", nil)
}

// Meeting: one meeting in full: the track, the track-local date and every race staged at the
// fixture with grade, distance, start time and status.
//
// Decode into Meeting.
func (c *Client) Meeting(meetingID interface{}) (*Envelope, error) {
	return c.Do("GET", "/meetings/"+esc(meetingID), nil)
}

// ---- dogs ----

// SearchDogs: find greyhounds by name, sire, dam or sex, the entry point for dog IDs used across
// the form, entries, prices and head-to-head endpoints.
//
// Filters: ids, name, sire, dam, sex, fuzzy, cursor, limit.
//
// Decode into []Dog.
func (c *Client) SearchDogs(p Params) (*Envelope, error) {
	return c.Do("GET", "/dogs/search", p)
}

// Dog: A greyhound's full profile: identity, colour, breeding, seasonality and career statistics
// including per-grade record and days since last run.
//
// Decode into Dog.
func (c *Client) Dog(dogID interface{}) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID), nil)
}

// DogForm: A greyhound's complete race-by-race history, newest first: track, grade, distance,
// trap, position, price, sectional, run time and weight.
//
// Filters: cursor, limit.
//
// Decode into []DogRun.
func (c *Client) DogForm(dogID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/form", p)
}

// DogTrials: A greyhound's trial runs, newest first: track, trial grade (T1 to T4), distance,
// going, trap, position, times and weight. Great Britain.
//
// Filters: cursor, limit.
//
// Decode into []DogTrial.
func (c *Client) DogTrials(dogID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/trials", p)
}

// DogEntries: A greyhound's declared upcoming runs: race, track, grade, distance, trap draw and
// track-local start time.
//
// Decode into []DogEntry.
func (c *Client) DogEntries(dogID interface{}) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/entries", nil)
}

// DogPrices: every historical run for a greyhound with its starting price and the exchange back and
// lay prices taken just before the off, factual market data across the dog's whole career.
//
// Filters: cursor, limit.
//
// Decode into []DogPrice.
func (c *Client) DogPrices(dogID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/prices", p)
}

// DogHeadToHead: compare two greyhounds directly: shared races, who finished ahead and how often,
// plus each dog's career record, the factual rivalry view.
//
// Decode into HeadToHead.
func (c *Client) DogHeadToHead(dogID, rivalID interface{}) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/head-to-head/"+esc(rivalID), nil)
}

// DogPace: how a greyhound RUNS a race rather than how fast: its average rank at the first bend,
// its average finish, and the gap between them. Positive means it passes runners, negative means
// it comes back to the field. Rebuilt nightly from every timed run.
//
// Decode into DogPace. Live Plus plan.
func (c *Client) DogPace(dogID interface{}) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/pace", nil)
}

// DogStats: career splits for one greyhound: strike rate by distance, trap, track, grade, going
// and trainer, with best and average winning times in each, what tends to happen, rather than what
// happened. Narrow every split to one track and distance with track_id and distance_m.
//
// Filters: track_id, distance_m, grade, date_from, date_to, group_by, trap, last_n, events.
//
// Decode into DogStats. Live Plus plan.
func (c *Client) DogStats(dogID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/stats", p)
}

// DogIdentity: whether one greyhound is held as two records, such as an Irish and a British one:
// the ids already joined to this dog, and other records that may be the same dog, with what matches
// and whether it is confirmed.
//
// Decode into DogIdentity.
func (c *Client) DogIdentity(dogID interface{}) (*Envelope, error) {
	return c.Do("GET", "/dogs/"+esc(dogID)+"/identity", nil)
}

// ---- trainers ----

// SearchTrainers: find greyhound trainers by name and get the trainer IDs used across the profile,
// runners and results endpoints.
//
// Filters: name (needed), fuzzy, cursor, limit.
//
// Decode into []Trainer.
func (c *Client) SearchTrainers(p Params) (*Envelope, error) {
	return c.Do("GET", "/trainers/search", p)
}

// Trainer: A trainer's profile with factual aggregates: runners and wins over the last 12 months,
// strike rate and the per-track breakdown.
//
// Decode into Trainer.
func (c *Client) Trainer(trainerID interface{}) (*Envelope, error) {
	return c.Do("GET", "/trainers/"+esc(trainerID), nil)
}

// TrainerRunners: every upcoming declared runner for a trainer across GB, AU and IE, with race,
// trap, grade, distance and track-local start time.
//
// Filters: region, cursor, limit.
//
// Decode into []TrainerEntry.
func (c *Client) TrainerRunners(trainerID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/trainers/"+esc(trainerID)+"/runners", p)
}

// TrainerResults: A trainer's historical results, newest first: every runner with race, position,
// price and time, filterable by date range.
//
// Filters: date_from, date_to, cursor, limit.
//
// Decode into []TrainerRun.
func (c *Client) TrainerResults(trainerID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/trainers/"+esc(trainerID)+"/results", p)
}

// TrainerStats: strike rate for one trainer split by track, distance, trap and grade over a
// rolling window, answering how a yard performs AT A GIVEN TRACK, which a flat results list
// cannot.
//
// Filters: months, track_id, distance_m, grade, date_from, date_to, group_by.
//
// Decode into TrainerStats. Live Plus plan.
func (c *Client) TrainerStats(trainerID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/trainers/"+esc(trainerID)+"/stats", p)
}

// ---- owners ----

// SearchOwners: find greyhound owners and syndicates by name, the entry point for owner IDs used
// on the owner profile endpoint.
//
// Filters: name (needed), cursor, limit.
//
// Decode into []Owner.
func (c *Client) SearchOwners(p Params) (*Envelope, error) {
	return c.Do("GET", "/owners/search", p)
}

// Owner: an owner or syndicate in full: registered greyhounds, upcoming entries and the results
// achieved under the ownership.
//
// Decode into Owner.
func (c *Client) Owner(ownerID interface{}) (*Envelope, error) {
	return c.Do("GET", "/owners/"+esc(ownerID), nil)
}

// OwnerStats: strike rate for one ownership by track, distance, trap and grade, and by trainer,
// the question only an owner can answer: which yards is this ownership actually winning with.
//
// Filters: months, track_id.
//
// Decode into OwnerStats. Live Plus plan.
func (c *Client) OwnerStats(ownerID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/owners/"+esc(ownerID)+"/stats", p)
}

// ---- tracks ----

// Tracks: every GB, AU and IE greyhound track that has raced in the last two weeks (courses
// currently running, not the all-time roster) with its region, IANA timezone, active flag,
// coordinates, the distances raced there and the grades it has actually carded in the last four
// weeks.
//
// Filters: ids, region.
//
// Decode into []Track.
func (c *Client) Tracks(p Params) (*Envelope, error) {
	return c.Do("GET", "/tracks", p)
}

// Track: one track's record: name, region, timezone, coordinates, active status, every distance
// raced there and the grades carded in the last four weeks.
//
// Decode into Track.
func (c *Client) Track(trackID interface{}) (*Envelope, error) {
	return c.Do("GET", "/tracks/"+esc(trackID), nil)
}

// TrackRaces: racecards and results at one track, filterable by track-local date range and
// lifecycle status.
//
// Filters: date_from, date_to, status, cursor, limit, page.
//
// Decode into []Race.
func (c *Client) TrackRaces(trackID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/tracks/"+esc(trackID)+"/races", p)
}

// TrackStats: descriptive statistics for a track: trap-by-trap win counts and percentages per
// distance, and the track record at each distance, recomputed nightly from results.
//
// Decode into TrackStats.
func (c *Client) TrackStats(trackID interface{}) (*Envelope, error) {
	return c.Do("GET", "/tracks/"+esc(trackID)+"/stats", nil)
}

// TrackTrapHistory: whether a trap wins more or less than it did: each trap's wins over the last 90
// days beside the year before, at one distance, with the last twelve months one by one.
//
// Filters: distance_m (required).
//
// Decode into TrapHistory.
func (c *Client) TrackTrapHistory(trackID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/tracks/"+esc(trackID)+"/trap-history", p)
}

// TrackStandardTimes: what a normal winning time and a normal sectional are at a track, for each
// distance and grade: the middle value and the range that half of them fall in, over any period of
// up to a year.
//
// Filters: distance_m, grade, date_from, date_to, going, cursor, limit.
//
// Decode into []StandardTime.
func (c *Client) TrackStandardTimes(trackID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/tracks/"+esc(trackID)+"/standard-times", p)
}

// TrackFastest: the fastest runs over one distance at a track in any period, ranked by run time, by
// adjusted time or by first sectional, up to 50 of them, each with the dog, going, grade, race and
// date.
//
// Filters: distance_m (needed), date_from, date_to, measure, one_per_dog, race_type, limit.
//
// Decode into []FastestRun.
func (c *Client) TrackFastest(trackID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/tracks/"+esc(trackID)+"/fastest", p)
}

// TrackWeatherEffect: what rain, wind and temperature usually do to run times at a track over one
// distance: the change in seconds for each band of weather, its likely range, and the runs, races
// and meetings behind it.
//
// Filters: distance_m (needed).
//
// Decode into WeatherEffect.
func (c *Client) TrackWeatherEffect(trackID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/tracks/"+esc(trackID)+"/weather-effect", p)
}

// ---- breeding ----

// Sires: every sire we hold figures for, searchable by name and sortable by runs, strike rate,
// wins against the market, early pace or debut wins. Great Britain and Ireland.
//
// Filters: name, sort, min_runs, active, cursor, limit.
//
// Decode into []Parent.
func (c *Client) Sires(p Params) (*Envelope, error) {
	return c.Do("GET", "/sires", p)
}

// SireStats: how a sire's offspring run: strike rate, wins against the market, early pace and
// debut wins, whole and split by region, distance, trap, age and track.
//
// Decode into ParentStats. Live Plus plan.
func (c *Client) SireStats(sireID interface{}) (*Envelope, error) {
	return c.Do("GET", "/sires/"+esc(sireID)+"/stats", nil)
}

// SireProgeny: every recorded offspring of a sire with each dog's career aggregates, the pedigree
// view for greyhound breeding research.
//
// Filters: cursor, limit.
//
// Decode into []Progeny.
func (c *Client) SireProgeny(sireID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/sires/"+esc(sireID)+"/progeny", p)
}

// Dams: every dam we hold figures for, searchable by name and sortable by runs, strike rate, wins
// against the market, early pace or debut wins. Great Britain and Ireland.
//
// Filters: name, sort, min_runs, active, cursor, limit.
//
// Decode into []Parent.
func (c *Client) Dams(p Params) (*Envelope, error) {
	return c.Do("GET", "/dams", p)
}

// DamStats: how a dam's offspring run: strike rate, wins against the market, early pace and debut
// wins, whole and split by region, distance, trap, age and track.
//
// Decode into ParentStats. Live Plus plan.
func (c *Client) DamStats(damID interface{}) (*Envelope, error) {
	return c.Do("GET", "/dams/"+esc(damID)+"/stats", nil)
}

// DamProgeny: every recorded offspring of a dam with each dog's career aggregates, mirroring the
// sire progeny endpoint.
//
// Filters: cursor, limit.
//
// Decode into []Progeny.
func (c *Client) DamProgeny(damID interface{}, p Params) (*Envelope, error) {
	return c.Do("GET", "/dams/"+esc(damID)+"/progeny", p)
}

// ---- platform ----

// Status: live health of the data pipeline: last sync per region, races currently awaiting
// results, and 24-hour delay statistics, the same numbers shown on the public status page.
//
// Decode into Status.
func (c *Client) Status() (*Envelope, error) {
	return c.Do("GET", "/status", nil)
}

// Coverage: every track and day: races carded, run, resulted and abandoned, with
// anything we never received named. On every key.
//
// Filters: date, region.
//
// Decode into Coverage.
func (c *Client) Coverage(p Params) (*Envelope, error) {
	return c.Do("GET", "/coverage", p)
}

// Usage: your own API key's consumption: requests today and this billing month, your plan's
// limits, and when each window resets.
//
// Decode into Usage.
func (c *Client) Usage() (*Envelope, error) {
	return c.Do("GET", "/usage", nil)
}

// Archive: the size of the dataset, counted rather than claimed: how many dogs, trainers, owners
// and tracks exist, how many runs and meetings, how many pace profiles and trap tables have been
// built, and races by track and distance with the earliest and latest date and how many carry
// starting prices, exchange prices and sectionals.
//
// Filters: region, tracks.
//
// Decode into Archive.
func (c *Client) Archive(p Params) (*Envelope, error) {
	return c.Do("GET", "/archive", p)
}

// ArchiveCompleteness: how full each field is at each track in each year: of the dogs that were
// placed, how many have a sectional, a going, a starting price or any of 15 fields. It also finds
// the tracks that have every field you need in every year you want to test.
//
// Filters: field, year_from, year_to, min_share, every_year, region, track_id, by, distance_m,
// cursor, limit.
//
// Decode into []FieldCompleteness.
func (c *Client) ArchiveCompleteness(p Params) (*Envelope, error) {
	return c.Do("GET", "/archive/completeness", p)
}

// Reference: decode tables for the whole API: race grades, regions and timezones, going
// descriptions and runner statuses.
//
// Decode into Reference.
func (c *Client) Reference() (*Envelope, error) {
	return c.Do("GET", "/reference", nil)
}

// FAQ: our own answers about keys, plans, limits, errors and the data. Nothing is counted.
//
// Filters: q, group, page, per_page.
//
// Decode into []FAQAnswer.
func (c *Client) FAQ(p Params) (*Envelope, error) {
	return c.Do("GET", "/faq", p)
}

// FAQAnswer: one answer by its id, such as faq_257. Nothing is counted.
//
// Decode into FAQAnswer.
func (c *Client) FAQAnswer(faqID interface{}) (*Envelope, error) {
	return c.Do("GET", "/faq/"+esc(faqID), nil)
}

// first is the filters of a call that took none in an earlier version.
func first(p []Params) Params {
	if len(p) == 0 {
		return nil
	}
	return p[0]
}
