package greyhoundapi

// The shape of every answer, generated from the same endpoint list as the documentation.
// A pointer is nil, and a list empty, when the figure is not known.

// TrackRef is part of an answer.
type TrackRef struct {
	TrackID   *int64   `json:"track_id"`
	Name      *string  `json:"name"`
	Region    *string  `json:"region"`
	Timezone  *string  `json:"timezone"`
	Latitude  *float64 `json:"latitude"`
	Longitude *float64 `json:"longitude"`
}

// LocalTime is part of an answer.
type LocalTime struct {
	UTC   *string `json:"utc"`
	Local *string `json:"local"`
}

// Off is part of an answer.
type Off struct {
	UTC    *string `json:"utc"`
	DelayS *int64  `json:"delay_s"`
}

// Freshness is part of an answer.
type Freshness struct {
	FirstSeen       *string `json:"first_seen"`
	ResultsReceived *string `json:"results_received"`
	ResultsDelayS   *int64  `json:"results_delay_s"`
	Updated         *string `json:"updated"`
}

// BeforeRace is part of an answer.
type BeforeRace struct {
	Rain6hMm     *float64 `json:"rain_6h_mm"`
	Rain24hMm    *float64 `json:"rain_24h_mm"`
	WindAvg6hKph *float64 `json:"wind_avg_6h_kph"`
}

// Weather is part of an answer.
type Weather struct {
	HourUTC     *string     `json:"hour_utc"`
	TempC       *float64    `json:"temp_c"`
	HumidityPct *float64    `json:"humidity_pct"`
	WindKph     *float64    `json:"wind_kph"`
	GustKph     *float64    `json:"gust_kph"`
	WindFrom    *string     `json:"wind_from"`
	WindDeg     *int64      `json:"wind_deg"`
	PrecipMm    *float64    `json:"precip_mm"`
	Conditions  *string     `json:"conditions"`
	BeforeRace  *BeforeRace `json:"before_race"`
	Source      *string     `json:"source"`
}

// TrainerRef is part of an answer.
type TrainerRef struct {
	TrainerID *int64  `json:"trainer_id"`
	Name      *string `json:"name"`
}

// OwnerRef is part of an answer.
type OwnerRef struct {
	OwnerID *int64  `json:"owner_id"`
	Name    *string `json:"name"`
}

// LastRace is part of an answer.
type LastRace struct {
	RaceID     *int64   `json:"race_id"`
	Start      *string  `json:"start"`
	KG         *float64 `json:"kg"`
	AgeMonths  *int64   `json:"age_months"`
	DaysBefore *float64 `json:"days_before"`
}

// Weight is part of an answer.
type Weight struct {
	KG       *float64  `json:"kg"`
	Status   *string   `json:"status"`
	LastRace *LastRace `json:"last_race"`
	ChangeKG *float64  `json:"change_kg"`
}

// StartingPrice is part of an answer.
type StartingPrice struct {
	Fraction *string  `json:"fraction"`
	Decimal  *float64 `json:"decimal"`
}

// Margin is part of an answer.
type Margin struct {
	Raw     *string  `json:"raw"`
	Lengths *float64 `json:"lengths"`
}

// Runner is part of an answer.
type Runner struct {
	Trap           *int64         `json:"trap"`
	Rug            *int64         `json:"rug"`
	DogID          *int64         `json:"dog_id"`
	DogName        *string        `json:"dog_name"`
	Sex            *string        `json:"sex"`
	Colour         *string        `json:"colour"`
	Born           *string        `json:"born"`
	AgeMonths      *int64         `json:"age_months"`
	Sire           *string        `json:"sire"`
	Dam            *string        `json:"dam"`
	Trainer        *TrainerRef    `json:"trainer"`
	Owner          *OwnerRef      `json:"owner"`
	WeightKG       *float64       `json:"weight_kg"`
	Weight         *Weight        `json:"weight"`
	HandicapMetres *int64         `json:"handicap_metres"`
	SP             *StartingPrice `json:"sp"`
	Position       *int64         `json:"position"`
	RunnerStatus   *string        `json:"runner_status"`
	Btn            *Margin        `json:"btn"`
}

// Betfair is part of an answer.
type Betfair struct {
	SelectionID *int64   `json:"selection_id"`
	BackPrice   *float64 `json:"back_price"`
	LayPrice    *float64 `json:"lay_price"`
	LastUpdate  *string  `json:"last_update"`
}

// ResultRunner is part of an answer.
type ResultRunner struct {
	Position          *int64         `json:"position"`
	Trap              *int64         `json:"trap"`
	Rug               *int64         `json:"rug"`
	DogID             *int64         `json:"dog_id"`
	DogName           *string        `json:"dog_name"`
	Trainer           *TrainerRef    `json:"trainer"`
	SP                *StartingPrice `json:"sp"`
	Btn               *Margin        `json:"btn"`
	SectionalS        *float64       `json:"sectional_s"`
	SectionalPosition *int64         `json:"sectional_position"`
	RunTimeS          *float64       `json:"run_time_s"`
	AvgSpeedKmh       *float64       `json:"avg_speed_kmh"`
	AvgSpeedMph       *float64       `json:"avg_speed_mph"`
	AdjustedTimeS     *float64       `json:"adjusted_time_s"`
	WeightKG          *float64       `json:"weight_kg"`
	Weight            *Weight        `json:"weight"`
	Betfair           *Betfair       `json:"betfair"`
	PriceAt           *PriceAt       `json:"price_at"`
}

// Received is part of an answer.
type Received struct {
	UTC    *string `json:"utc"`
	DelayS *int64  `json:"delay_s"`
}

// RaceResult is part of an answer.
type RaceResult struct {
	ResultStatus     *string          `json:"result_status"`
	Positions        []ResultRunner   `json:"positions"`
	ForecastDividend *string          `json:"forecast_dividend"`
	TricastDividend  *string          `json:"tricast_dividend"`
	PrizeMoney       *string          `json:"prize_money"`
	Off              *Off             `json:"off"`
	Received         *Received        `json:"received"`
	Weather          *Weather         `json:"weather"`
	WeatherAbsent    *string          `json:"weather_absent"`
	AllRunners       []DeclaredRunner `json:"all_runners"`
}

// Race is part of an answer.
type Race struct {
	RaceID         *int64      `json:"race_id"`
	MeetingID      *int64      `json:"meeting_id"`
	Region         *string     `json:"region"`
	Track          *TrackRef   `json:"track"`
	RaceNumber     *int64      `json:"race_number"`
	Grade          *string     `json:"grade"`
	ClassLetter    *string     `json:"class_letter"`
	ClassNumber    *int64      `json:"class_number"`
	DistanceM      *int64      `json:"distance_m"`
	RaceType       *string     `json:"race_type"`
	IsHandicap     *bool       `json:"is_handicap"`
	Going          *string     `json:"going"`
	FieldSize      *int64      `json:"field_size"`
	ScheduledStart *LocalTime  `json:"scheduled_start"`
	StartTimeKnown *bool       `json:"start_time_known"`
	Status         *string     `json:"status"`
	Off            *Off        `json:"off"`
	Freshness      *Freshness  `json:"freshness"`
	Weather        *Weather    `json:"weather"`
	Runners        []Runner    `json:"runners"`
	Result         *RaceResult `json:"result"`
	WeatherAbsent  *string     `json:"weather_absent"`
}

// RaceWeather is part of an answer.
type RaceWeather struct {
	RaceID        *int64    `json:"race_id"`
	Region        *string   `json:"region"`
	Track         *TrackRef `json:"track"`
	MatchedOn     *string   `json:"matched_on"`
	Weather       *Weather  `json:"weather"`
	WeatherAbsent *string   `json:"weather_absent"`
}

// InRunning is part of an answer.
type InRunning struct {
	Summary *string             `json:"summary"`
	Events  []map[string]string `json:"events"`
}

// Comment is part of an answer.
type Comment struct {
	InRunning *InRunning `json:"in_running"`
}

// RaceCommentsRunner is part of an answer.
type RaceCommentsRunner struct {
	Trap     *int64   `json:"trap"`
	DogID    *int64   `json:"dog_id"`
	DogName  *string  `json:"dog_name"`
	Position *int64   `json:"position"`
	Comments *Comment `json:"comments"`
}

// RaceComments is part of an answer.
type RaceComments struct {
	RaceID         *int64               `json:"race_id"`
	Region         *string              `json:"region"`
	Track          *TrackRef            `json:"track"`
	RaceNumber     *int64               `json:"race_number"`
	ScheduledStart *string              `json:"scheduled_start"`
	Status         *string              `json:"status"`
	Kind           *string              `json:"kind"`
	Runners        []RaceCommentsRunner `json:"runners"`
}

// WriteupRunner is part of an answer.
type WriteupRunner struct {
	Trap     *int64  `json:"trap"`
	DogID    *int64  `json:"dog_id"`
	DogName  *string `json:"dog_name"`
	Position *int64  `json:"position"`
	Line     *string `json:"line"`
}

// Writeup is part of an answer.
type Writeup struct {
	Headline  *string         `json:"headline"`
	Preview   *string         `json:"preview"`
	Report    *string         `json:"report"`
	Runners   []WriteupRunner `json:"runners"`
	WrittenAt *string         `json:"written_at"`
}

// RaceWriteupDetail is part of an answer.
type RaceWriteupDetail struct {
	RaceID         *int64    `json:"race_id"`
	Region         *string   `json:"region"`
	Track          *TrackRef `json:"track"`
	RaceNumber     *int64    `json:"race_number"`
	ScheduledStart *string   `json:"scheduled_start"`
	Status         *string   `json:"status"`
	Writeup        *Writeup  `json:"writeup"`
}

// RaceWriteupRunner is part of an answer.
type RaceWriteupRunner struct {
	Trap     *int64  `json:"trap"`
	DogID    *int64  `json:"dog_id"`
	DogName  *string `json:"dog_name"`
	Position *int64  `json:"position"`
	Line     *string `json:"line"`
}

// RaceWriteup is part of an answer.
type RaceWriteup struct {
	RaceID         *int64              `json:"race_id"`
	Region         *string             `json:"region"`
	Track          *TrackRef           `json:"track"`
	RaceNumber     *int64              `json:"race_number"`
	ScheduledStart *string             `json:"scheduled_start"`
	Status         *string             `json:"status"`
	Preview        *string             `json:"preview"`
	WrittenAt      *string             `json:"written_at"`
	Headline       *string             `json:"headline"`
	Report         *string             `json:"report"`
	Runners        []RaceWriteupRunner `json:"runners"`
}

// CommentsVocabularyInRunning is part of an answer.
type CommentsVocabularyInRunning struct {
	Regions []string          `json:"regions"`
	Events  map[string]string `json:"events"`
	Places  map[string]string `json:"places"`
	About   *string           `json:"about"`
}

// PreRace is part of an answer.
type PreRace struct {
	Regions  []string          `json:"regions"`
	Verdicts map[string]string `json:"verdicts"`
	Traits   map[string]string `json:"traits"`
	About    *string           `json:"about"`
}

// CommentsVocabulary is part of an answer.
type CommentsVocabulary struct {
	InRunning *CommentsVocabularyInRunning `json:"in_running"`
	PreRace   *PreRace                     `json:"pre_race"`
}

// Result is part of an answer.
type Result struct {
	Received *string `json:"received"`
	DelayS   *int64  `json:"delay_s"`
}

// RaceStatus is part of an answer.
type RaceStatus struct {
	RaceID         *int64     `json:"race_id"`
	Status         *string    `json:"status"`
	ScheduledStart *LocalTime `json:"scheduled_start"`
	Off            *Off       `json:"off"`
	Results        *Result    `json:"results"`
	ResultStatus   *string    `json:"result_status"`
}

// BucketDog is part of an answer.
type BucketDog struct {
	Runs      *int64   `json:"runs"`
	Wins      *int64   `json:"wins"`
	Places    *int64   `json:"places"`
	WinPct    *float64 `json:"win_pct"`
	PlacePct  *float64 `json:"place_pct"`
	AvgVsParS *float64 `json:"avg_vs_par_s"`
	Note      *string  `json:"note"`
}

// Pace is part of an answer.
type Pace struct {
	AvgSplitVsParS    *float64 `json:"avg_split_vs_par_s"`
	AvgClosingVsParS  *float64 `json:"avg_closing_vs_par_s"`
	RunsWithSectional *float64 `json:"runs_with_sectional"`
}

// AllDog is part of an answer.
type AllDog struct {
	Runs      *int64   `json:"runs"`
	WinPct    *float64 `json:"win_pct"`
	PlacePct  *float64 `json:"place_pct"`
	AvgVsParS *float64 `json:"avg_vs_par_s"`
	Pace      *Pace    `json:"pace"`
}

// Bucket is part of an answer.
type Bucket struct {
	Days        *string    `json:"days"`
	Description *string    `json:"description"`
	Dog         *BucketDog `json:"dog"`
	AllDogs     *AllDog    `json:"all_dogs"`
}

// Scope is part of an answer.
type Scope struct {
	MinRunsForRate   *float64 `json:"min_runs_for_rate"`
	PopulationWindow *string  `json:"population_window"`
	Note             *string  `json:"note"`
}

// DogLayoff is part of an answer.
type DogLayoff struct {
	DogID   *int64   `json:"dog_id"`
	Name    *string  `json:"name"`
	Region  *string  `json:"region"`
	Buckets []Bucket `json:"buckets"`
	Scope   *Scope   `json:"scope"`
	Note    *string  `json:"note"`
}

// Filter is part of an answer.
type Filter struct {
	TrackID   *int64   `json:"track_id"`
	DistanceM *int64   `json:"distance_m"`
	Window    *float64 `json:"window"`
}

// Run is part of an answer.
type Run struct {
	Date       *string  `json:"date"`
	Track      *string  `json:"track"`
	DistanceM  *int64   `json:"distance_m"`
	Grade      *string  `json:"grade"`
	Trap       *int64   `json:"trap"`
	Position   *int64   `json:"position"`
	TimeS      *float64 `json:"time_s"`
	ParS       *float64 `json:"par_s"`
	VsParS     *float64 `json:"vs_par_s"`
	SectionalS *float64 `json:"sectional_s"`
}

// Trend is part of an answer.
type Trend struct {
	Runs           *int64   `json:"runs"`
	RunsWithPar    *float64 `json:"runs_with_par"`
	Window         *string  `json:"window"`
	VsParChangeS   *float64 `json:"vs_par_change_s"`
	RunToRunStdevS *float64 `json:"run_to_run_stdev_s"`
	Note           *string  `json:"note"`
}

// DogTrend is part of an answer.
type DogTrend struct {
	DogID  *int64  `json:"dog_id"`
	Name   *string `json:"name"`
	Filter *Filter `json:"filter"`
	Runs   []Run   `json:"runs"`
	Trend  *Trend  `json:"trend"`
	Note   *string `json:"note"`
}

// Matching is part of an answer.
type Matching struct {
	Axes     []string      `json:"axes"`
	Relaxed  []interface{} `json:"relaxed"`
	Window   *string       `json:"window"`
	Found    *float64      `json:"found"`
	Returned *float64      `json:"returned"`
	Note     *string       `json:"note"`
}

// DiffersOn is part of an answer.
type DiffersOn struct {
	Field *string     `json:"field"`
	This  interface{} `json:"this"`
	That  interface{} `json:"that"`
}

// PrecedentResult is part of an answer.
type PrecedentResult struct {
	WinnerTrap      *int64   `json:"winner_trap"`
	WinningTimeS    *float64 `json:"winning_time_s"`
	VsParS          *float64 `json:"vs_par_s"`
	WinnerSPDecimal *float64 `json:"winner_sp_decimal"`
}

// Precedent is part of an answer.
type Precedent struct {
	RaceID    *int64           `json:"race_id"`
	Date      *string          `json:"date"`
	Grade     *string          `json:"grade"`
	FieldSize *int64           `json:"field_size"`
	MatchedOn []string         `json:"matched_on"`
	DiffersOn []DiffersOn      `json:"differs_on"`
	Result    *PrecedentResult `json:"result"`
}

// RacePrecedents is part of an answer.
type RacePrecedents struct {
	RaceID     *int64      `json:"race_id"`
	Track      *TrackRef   `json:"track"`
	DistanceM  *int64      `json:"distance_m"`
	Grade      *string     `json:"grade"`
	FieldSize  *int64      `json:"field_size"`
	Going      *float64    `json:"going"`
	Matching   *Matching   `json:"matching"`
	Precedents []Precedent `json:"precedents"`
	Note       *string     `json:"note"`
}

// Field is part of an answer.
type Field struct {
	Runners         *int64   `json:"runners"`
	AvgFirstSplitS  *float64 `json:"avg_first_split_s"`
	WithSplitFigure *int64   `json:"with_split_figure"`
}

// RaceFieldRunnerPace is part of an answer.
type RaceFieldRunnerPace struct {
	AvgFirstSplitS *float64 `json:"avg_first_split_s"`
	Runs           *int64   `json:"runs"`
}

// Here is part of an answer.
type Here struct {
	Runs   *int64   `json:"runs"`
	Wins   *int64   `json:"wins"`
	Places *int64   `json:"places"`
	WinPct *float64 `json:"win_pct"`
	Scope  *string  `json:"scope"`
}

// FromThisTrap is part of an answer.
type FromThisTrap struct {
	TrackTrapWinPct *float64 `json:"track_trap_win_pct"`
	TrackTrapRuns   *int64   `json:"track_trap_runs"`
}

// AtThisGrade is part of an answer.
type AtThisGrade struct {
	Grade  *string  `json:"grade"`
	Runs   *int64   `json:"runs"`
	Wins   *int64   `json:"wins"`
	WinPct *float64 `json:"win_pct"`
}

// Layoff is part of an answer.
type Layoff struct {
	DaysSinceLastRun *float64 `json:"days_since_last_run"`
	Band             *string  `json:"band"`
	BandRuns         *int64   `json:"band_runs"`
	BandWins         *int64   `json:"band_wins"`
	BandWinPct       *float64 `json:"band_win_pct"`
}

// RaceFieldRunner is part of an answer.
type RaceFieldRunner struct {
	Trap         *int64               `json:"trap"`
	DogID        *int64               `json:"dog_id"`
	DogName      *string              `json:"dog_name"`
	Pace         *RaceFieldRunnerPace `json:"pace"`
	Here         *Here                `json:"here"`
	FromThisTrap *FromThisTrap        `json:"from_this_trap"`
	AtThisGrade  *AtThisGrade         `json:"at_this_grade"`
	Layoff       *Layoff              `json:"layoff"`
}

// Thin is part of an answer.
type Thin struct {
	Trap    *int64  `json:"trap"`
	DogName *string `json:"dog_name"`
	Reason  *string `json:"reason"`
	MinRuns *int64  `json:"min_runs"`
}

// RaceField is part of an answer.
type RaceField struct {
	RaceID               *int64            `json:"race_id"`
	Region               *string           `json:"region"`
	Track                *TrackRef         `json:"track"`
	DistanceM            *int64            `json:"distance_m"`
	Grade                *string           `json:"grade"`
	IsHandicap           *bool             `json:"is_handicap"`
	ScheduledStart       *LocalTime        `json:"scheduled_start"`
	Field                *Field            `json:"field"`
	Runners              []RaceFieldRunner `json:"runners"`
	Thin                 []Thin            `json:"thin"`
	FormStateComputedUTC *string           `json:"form_state_computed_utc"`
	Note                 *string           `json:"note"`
}

// Trap is part of an answer.
type Trap struct {
	Trap   *int64   `json:"trap"`
	Wins   *int64   `json:"wins"`
	WinPct *float64 `json:"win_pct"`
}

// TrapBias is part of an answer.
type TrapBias struct {
	SampleRaces  *int64   `json:"sample_races"`
	EvenBreakPct *float64 `json:"even_break_pct"`
	Traps        []Trap   `json:"traps"`
	Note         *string  `json:"note"`
}

// WinningTime is part of an answer.
type WinningTime struct {
	SampleRaces *int64   `json:"sample_races"`
	Window      *string  `json:"window"`
	AverageS    *float64 `json:"average_s"`
	FastestS    *float64 `json:"fastest_s"`
	StdevS      *float64 `json:"stdev_s"`
}

// ConditionField is part of an answer.
type ConditionField struct {
	Runners          *int64   `json:"runners"`
	AvgCareerWinPct  *float64 `json:"avg_career_win_pct"`
	AvgCareerRuns    *float64 `json:"avg_career_runs"`
	LeastExperienced *float64 `json:"least_experienced"`
	MostExperienced  *float64 `json:"most_experienced"`
}

// Condition is part of an answer.
type Condition struct {
	TrapBias    *TrapBias       `json:"trap_bias"`
	WinningTime *WinningTime    `json:"winning_time"`
	Field       *ConditionField `json:"field"`
}

// QuickestAway is part of an answer.
type QuickestAway struct {
	Trap    *int64  `json:"trap"`
	DogName *string `json:"dog_name"`
}

// SlowestAway is part of an answer.
type SlowestAway struct {
	Trap    *int64  `json:"trap"`
	DogName *string `json:"dog_name"`
}

// WithoutData is part of an answer.
type WithoutData struct {
	Trap    *int64  `json:"trap"`
	DogID   *int64  `json:"dog_id"`
	DogName *string `json:"dog_name"`
	Runs    *int64  `json:"runs"`
	Reason  *string `json:"reason"`
}

// RaceAnalysisPaceScope is part of an answer.
type RaceAnalysisPaceScope struct {
	Window       *string `json:"window"`
	SameTrack    *bool   `json:"same_track"`
	SameDistance *bool   `json:"same_distance"`
	Handicaps    *string `json:"handicaps"`
	MinRuns      *int64  `json:"min_runs"`
	Note         *string `json:"note"`
}

// RaceAnalysisPace is part of an answer.
type RaceAnalysisPace struct {
	FieldAvgFirstSplitS *float64               `json:"field_avg_first_split_s"`
	SpreadS             *float64               `json:"spread_s"`
	QuickestAway        *QuickestAway          `json:"quickest_away"`
	SlowestAway         *SlowestAway           `json:"slowest_away"`
	WithData            *int64                 `json:"with_data"`
	WithoutData         []WithoutData          `json:"without_data"`
	Scope               *RaceAnalysisPaceScope `json:"scope"`
}

// RaceAnalysisRunnerPace is part of an answer.
type RaceAnalysisRunnerPace struct {
	AvgFirstSplitS *float64 `json:"avg_first_split_s"`
	BestS          *float64 `json:"best_s"`
	VsFieldS       *float64 `json:"vs_field_s"`
	Runs           *int64   `json:"runs"`
}

// RaceAnalysisRunner is part of an answer.
type RaceAnalysisRunner struct {
	Trap    *int64                  `json:"trap"`
	DogID   *int64                  `json:"dog_id"`
	DogName *string                 `json:"dog_name"`
	Pace    *RaceAnalysisRunnerPace `json:"pace"`
}

// RaceAnalysis is part of an answer.
type RaceAnalysis struct {
	RaceID     *int64               `json:"race_id"`
	Track      *TrackRef            `json:"track"`
	DistanceM  *int64               `json:"distance_m"`
	Grade      *string              `json:"grade"`
	Going      *string              `json:"going"`
	IsHandicap *bool                `json:"is_handicap"`
	Conditions *Condition           `json:"conditions"`
	Pace       *RaceAnalysisPace    `json:"pace"`
	Runners    []RaceAnalysisRunner `json:"runners"`
	Note       *string              `json:"note"`
}

// EarlyPace is part of an answer.
type EarlyPace struct {
	Trap           *int64   `json:"trap"`
	DogID          *int64   `json:"dog_id"`
	DogName        *string  `json:"dog_name"`
	AvgFirstSplitS *float64 `json:"avg_first_split_s"`
	BestS          *float64 `json:"best_s"`
	Runs           *int64   `json:"runs"`
	VsFieldS       *float64 `json:"vs_field_s"`
}

// RacePaceField is part of an answer.
type RacePaceField struct {
	AvgFirstSplitS *float64      `json:"avg_first_split_s"`
	SpreadS        *float64      `json:"spread_s"`
	WithData       *int64        `json:"with_data"`
	WithoutData    []WithoutData `json:"without_data"`
}

// RacePaceScope is part of an answer.
type RacePaceScope struct {
	Window       *string `json:"window"`
	SameTrack    *bool   `json:"same_track"`
	SameDistance *bool   `json:"same_distance"`
	Handicaps    *string `json:"handicaps"`
	MinRuns      *int64  `json:"min_runs"`
	Note         *string `json:"note"`
}

// MapRunner is part of an answer.
type MapRunner struct {
	Trap               *int64   `json:"trap"`
	DogID              *int64   `json:"dog_id"`
	DogName            *string  `json:"dog_name"`
	SplitRank          *int64   `json:"split_rank"`
	LengthsOffQuickest *float64 `json:"lengths_off_quickest"`
	Band               *string  `json:"band"`
	AvgFirstSplitS     *float64 `json:"avg_first_split_s"`
	Runs               *int64   `json:"runs"`
	Reason             *string  `json:"reason"`
}

// Map is part of an answer.
type Map struct {
	Runners          []MapRunner `json:"runners"`
	SecondsPerLength *float64    `json:"seconds_per_length"`
	Bands            *string     `json:"bands"`
	Note             *string     `json:"note"`
}

// RacePace is part of an answer.
type RacePace struct {
	RaceID     *int64         `json:"race_id"`
	Track      *TrackRef      `json:"track"`
	DistanceM  *int64         `json:"distance_m"`
	Grade      *string        `json:"grade"`
	IsHandicap *bool          `json:"is_handicap"`
	EarlyPace  []EarlyPace    `json:"early_pace"`
	Field      *RacePaceField `json:"field"`
	Scope      *RacePaceScope `json:"scope"`
	Map        *Map           `json:"map"`
	Note       *string        `json:"note"`
}

// RaceConditionsField is part of an answer.
type RaceConditionsField struct {
	Runners          *int64   `json:"runners"`
	AvgCareerWinPct  *float64 `json:"avg_career_win_pct"`
	AvgCareerRuns    *float64 `json:"avg_career_runs"`
	LeastExperienced *float64 `json:"least_experienced"`
	MostExperienced  *float64 `json:"most_experienced"`
}

// RaceConditions is part of an answer.
type RaceConditions struct {
	RaceID      *int64               `json:"race_id"`
	Track       *TrackRef            `json:"track"`
	DistanceM   *int64               `json:"distance_m"`
	Grade       *string              `json:"grade"`
	Going       *string              `json:"going"`
	TrapBias    *TrapBias            `json:"trap_bias"`
	WinningTime *WinningTime         `json:"winning_time"`
	Field       *RaceConditionsField `json:"field"`
	Note        *string              `json:"note"`
}

// Form is part of an answer.
type Form struct {
	RaceID            *int64         `json:"race_id"`
	DateLocal         *string        `json:"date_local"`
	Track             *string        `json:"track"`
	Grade             *string        `json:"grade"`
	DistanceM         *int64         `json:"distance_m"`
	Trap              *int64         `json:"trap"`
	Position          *int64         `json:"position"`
	RunnerStatus      *string        `json:"runner_status"`
	Btn               *Margin        `json:"btn"`
	SP                *StartingPrice `json:"sp"`
	SectionalS        *float64       `json:"sectional_s"`
	RunTimeS          *float64       `json:"run_time_s"`
	WeightKG          *float64       `json:"weight_kg"`
	SectionalPosition *int64         `json:"sectional_position"`
}

// RaceFormRunner is part of an answer.
type RaceFormRunner struct {
	Trap           *int64         `json:"trap"`
	Rug            *int64         `json:"rug"`
	DogID          *int64         `json:"dog_id"`
	DogName        *string        `json:"dog_name"`
	Sex            *string        `json:"sex"`
	Colour         *string        `json:"colour"`
	Born           *string        `json:"born"`
	AgeMonths      *int64         `json:"age_months"`
	Sire           *string        `json:"sire"`
	Dam            *string        `json:"dam"`
	Trainer        *TrainerRef    `json:"trainer"`
	Owner          *OwnerRef      `json:"owner"`
	WeightKG       *float64       `json:"weight_kg"`
	Weight         *Weight        `json:"weight"`
	HandicapMetres *int64         `json:"handicap_metres"`
	SP             *StartingPrice `json:"sp"`
	Position       *int64         `json:"position"`
	RunnerStatus   *string        `json:"runner_status"`
	Btn            *Margin        `json:"btn"`
	Form           []Form         `json:"form"`
}

// RaceForm is part of an answer.
type RaceForm struct {
	RaceID         *int64           `json:"race_id"`
	MeetingID      *int64           `json:"meeting_id"`
	Region         *string          `json:"region"`
	Track          *TrackRef        `json:"track"`
	RaceNumber     *int64           `json:"race_number"`
	Grade          *string          `json:"grade"`
	ClassLetter    *string          `json:"class_letter"`
	ClassNumber    *int64           `json:"class_number"`
	DistanceM      *int64           `json:"distance_m"`
	RaceType       *string          `json:"race_type"`
	IsHandicap     *bool            `json:"is_handicap"`
	Going          *string          `json:"going"`
	FieldSize      *int64           `json:"field_size"`
	ScheduledStart *LocalTime       `json:"scheduled_start"`
	StartTimeKnown *bool            `json:"start_time_known"`
	Status         *string          `json:"status"`
	Off            *Off             `json:"off"`
	Freshness      *Freshness       `json:"freshness"`
	Runners        []RaceFormRunner `json:"runners"`
	Result         *RaceResult      `json:"result"`
}

// RaceMarketRunner is part of an answer.
type RaceMarketRunner struct {
	Trap    *int64         `json:"trap"`
	DogID   *int64         `json:"dog_id"`
	DogName *string        `json:"dog_name"`
	SP      *StartingPrice `json:"sp"`
	Betfair *Betfair       `json:"betfair"`
}

// RaceMarket is part of an answer.
type RaceMarket struct {
	RaceID           *int64             `json:"race_id"`
	BetfairMarketID  *string            `json:"betfair_market_id"`
	TotalMarketValue *float64           `json:"total_market_value"`
	Runners          []RaceMarketRunner `json:"runners"`
}

// BreakdownRow is part of an answer.
type BreakdownRow struct {
	Group          *string  `json:"group"`
	Label          *string  `json:"label"`
	Races          *int64   `json:"races"`
	SharePct       *float64 `json:"share_pct"`
	Ran            *int64   `json:"ran"`
	Won            *int64   `json:"won"`
	WinPct         *float64 `json:"win_pct"`
	EvenPct        *float64 `json:"even_pct"`
	Stakes         *float64 `json:"stakes"`
	Returned       *float64 `json:"returned"`
	ReturnPer1     *float64 `json:"return_per_1"`
	Hits           *int64   `json:"hits"`
	HitPct         *float64 `json:"hit_pct"`
	LedEarly       *int64   `json:"led_early"`
	LedEarlyPct    *float64 `json:"led_early_pct"`
	LedEarlyWonPct *float64 `json:"led_early_won_pct"`
	EvenWhenRanPct *float64 `json:"even_when_ran_pct"`
	RoiPct         *float64 `json:"roi_pct"`
	WonWhenRanPct  *float64 `json:"won_when_ran_pct"`
}

// MeetingRace is part of an answer.
type MeetingRace struct {
	RaceID         *int64     `json:"race_id"`
	RaceNumber     *int64     `json:"race_number"`
	Grade          *string    `json:"grade"`
	DistanceM      *int64     `json:"distance_m"`
	ScheduledStart *LocalTime `json:"scheduled_start"`
	StartTimeKnown *bool      `json:"start_time_known"`
	Status         *string    `json:"status"`
	FieldSize      *int64     `json:"field_size"`
}

// Meeting is part of an answer.
type Meeting struct {
	MeetingID *int64        `json:"meeting_id"`
	Track     *TrackRef     `json:"track"`
	DateLocal *string       `json:"date_local"`
	Races     []MeetingRace `json:"races"`
}

// CalendarDay is part of an answer.
type CalendarDay struct {
	Date     *string `json:"date"`
	TrackID  *int64  `json:"track_id"`
	Track    *string `json:"track"`
	Region   *string `json:"region"`
	Meetings *int64  `json:"meetings"`
	Races    *int64  `json:"races"`
}

// TrackSpeed is part of an answer.
type TrackSpeed struct {
	MeasuredVsParS    *float64 `json:"measured_vs_par_s"`
	SpreadS           *float64 `json:"spread_s"`
	RacesMeasured     *float64 `json:"races_measured"`
	PublishedGoing    *float64 `json:"published_going"`
	PublishedImpliesS *float64 `json:"published_implies_s"`
	AgreementS        *float64 `json:"agreement_s"`
	Note              *string  `json:"note"`
}

// Fastest is part of an answer.
type Fastest struct {
	RaceID *int64   `json:"race_id"`
	VsParS *float64 `json:"vs_par_s"`
}

// Summary is part of an answer.
type Summary struct {
	Races          *int64   `json:"races"`
	RacesWithTimes *float64 `json:"races_with_times"`
	DistancesM     []int64  `json:"distances_m"`
	Grades         []string `json:"grades"`
	Fastest        *Fastest `json:"fastest"`
}

// TrapWins is part of an answer.
type TrapWins struct {
	Trap *int64 `json:"trap"`
	Wins *int64 `json:"wins"`
}

// MeetingAnalysisRace is part of an answer.
type MeetingAnalysisRace struct {
	RaceID       *int64   `json:"race_id"`
	RaceNumber   *int64   `json:"race_number"`
	Grade        *string  `json:"grade"`
	DistanceM    *int64   `json:"distance_m"`
	WinnerTrap   *int64   `json:"winner_trap"`
	WinningTimeS *float64 `json:"winning_time_s"`
	VsParS       *float64 `json:"vs_par_s"`
}

// MeetingAnalysis is part of an answer.
type MeetingAnalysis struct {
	MeetingID  *int64                `json:"meeting_id"`
	Track      *TrackRef             `json:"track"`
	DateLocal  *string               `json:"date_local"`
	TrackSpeed *TrackSpeed           `json:"track_speed"`
	Summary    *Summary              `json:"summary"`
	TrapWins   []TrapWins            `json:"trap_wins"`
	Races      []MeetingAnalysisRace `json:"races"`
	Note       *string               `json:"note"`
}

// ByGrade is part of an answer.
type ByGrade struct {
	Grade *string `json:"grade"`
	Races *int64  `json:"races"`
	Wins  *int64  `json:"wins"`
}

// Career is part of an answer.
type Career struct {
	TotalRaces       *int64    `json:"total_races"`
	TotalWins        *int64    `json:"total_wins"`
	WinPct           *float64  `json:"win_pct"`
	ByGrade          []ByGrade `json:"by_grade"`
	FirstRun         *string   `json:"first_run"`
	LastRun          *string   `json:"last_run"`
	DaysSinceLastRun *float64  `json:"days_since_last_run"`
}

// Dog is part of an answer.
type Dog struct {
	DogID      *int64   `json:"dog_id"`
	Name       *string  `json:"name"`
	Born       *string  `json:"born"`
	AgeMonths  *int64   `json:"age_months"`
	Sex        *string  `json:"sex"`
	Colour     *string  `json:"colour"`
	Season     *string  `json:"season"`
	Sire       *string  `json:"sire"`
	Dam        *string  `json:"dam"`
	Career     *Career  `json:"career"`
	MatchType  *string  `json:"match_type"`
	MatchScore *float64 `json:"match_score"`
}

// DogRun is part of an answer.
type DogRun struct {
	RaceID            *int64         `json:"race_id"`
	DateLocal         *string        `json:"date_local"`
	Track             *string        `json:"track"`
	Grade             *string        `json:"grade"`
	DistanceM         *int64         `json:"distance_m"`
	Trap              *int64         `json:"trap"`
	Position          *int64         `json:"position"`
	RunnerStatus      *string        `json:"runner_status"`
	Btn               *Margin        `json:"btn"`
	SP                *StartingPrice `json:"sp"`
	SectionalS        *float64       `json:"sectional_s"`
	RunTimeS          *float64       `json:"run_time_s"`
	WeightKG          *float64       `json:"weight_kg"`
	SectionalPosition *int64         `json:"sectional_position"`
}

// DogTrial is part of an answer.
type DogTrial struct {
	TrialID       *int64   `json:"trial_id"`
	DateLocal     *string  `json:"date_local"`
	Track         *string  `json:"track"`
	Grade         *string  `json:"grade"`
	DistanceM     *int64   `json:"distance_m"`
	Going         *string  `json:"going"`
	Dogs          *int64   `json:"dogs"`
	Trap          *int64   `json:"trap"`
	Position      *int64   `json:"position"`
	Btn           *Margin  `json:"btn"`
	SectionalS    *float64 `json:"sectional_s"`
	RunTimeS      *float64 `json:"run_time_s"`
	AdjustedTimeS *float64 `json:"adjusted_time_s"`
	WeightKG      *float64 `json:"weight_kg"`
}

// DogEntry is part of an answer.
type DogEntry struct {
	RaceID         *int64     `json:"race_id"`
	Track          *string    `json:"track"`
	Grade          *string    `json:"grade"`
	DistanceM      *int64     `json:"distance_m"`
	Trap           *int64     `json:"trap"`
	ScheduledStart *LocalTime `json:"scheduled_start"`
}

// DogPrice is part of an answer.
type DogPrice struct {
	RaceID    *int64         `json:"race_id"`
	DateLocal *string        `json:"date_local"`
	Track     *string        `json:"track"`
	Position  *int64         `json:"position"`
	SP        *StartingPrice `json:"sp"`
	Betfair   *Betfair       `json:"betfair"`
}

// HeadToHeadDogCareer is part of an answer.
type HeadToHeadDogCareer struct {
	TotalRaces *int64   `json:"total_races"`
	TotalWins  *int64   `json:"total_wins"`
	WinPct     *float64 `json:"win_pct"`
}

// HeadToHeadDog is part of an answer.
type HeadToHeadDog struct {
	DogID  *int64               `json:"dog_id"`
	Name   *string              `json:"name"`
	Career *HeadToHeadDogCareer `json:"career"`
}

// HeadToHeadRace is part of an answer.
type HeadToHeadRace struct {
	RaceID    *int64              `json:"race_id"`
	DateLocal *string             `json:"date_local"`
	Track     *string             `json:"track"`
	Grade     *string             `json:"grade"`
	DistanceM *int64              `json:"distance_m"`
	Positions map[string]*float64 `json:"positions"`
}

// HeadToHead is part of an answer.
type HeadToHead struct {
	Dogs          []HeadToHeadDog     `json:"dogs"`
	SharedRaces   *int64              `json:"shared_races"`
	FinishedAhead map[string]*float64 `json:"finished_ahead"`
	Races         []HeadToHeadRace    `json:"races"`
}

// DogPaceDog is part of an answer.
type DogPaceDog struct {
	DogID *int64  `json:"dog_id"`
	Name  *string `json:"name"`
}

// DogPacePace is part of an answer.
type DogPacePace struct {
	Runs            *int64   `json:"runs"`
	RunsFullField   *float64 `json:"runs_full_field"`
	Profile         *string  `json:"profile"`
	Reliability     *float64 `json:"reliability"`
	AvgBendRank     *float64 `json:"avg_bend_rank"`
	AvgFinish       *float64 `json:"avg_finish"`
	PositionGain    *float64 `json:"position_gain"`
	GainConsistency *float64 `json:"gain_consistency"`
	LedAtBend       *float64 `json:"led_at_bend"`
	Top2AtBend      *float64 `json:"top_2_at_bend"`
	WinRate         *float64 `json:"win_rate"`
}

// ByTrip is part of an answer.
type ByTrip struct {
	Track           *TrackRef `json:"track"`
	DistanceM       *int64    `json:"distance_m"`
	Runs            *int64    `json:"runs"`
	RunsFullField   *float64  `json:"runs_full_field"`
	Profile         *string   `json:"profile"`
	Reliability     *float64  `json:"reliability"`
	AvgBendRank     *float64  `json:"avg_bend_rank"`
	AvgFinish       *float64  `json:"avg_finish"`
	PositionGain    *float64  `json:"position_gain"`
	GainConsistency *float64  `json:"gain_consistency"`
	LedAtBend       *float64  `json:"led_at_bend"`
	Top2AtBend      *float64  `json:"top_2_at_bend"`
	WinRate         *float64  `json:"win_rate"`
}

// MinimumRun is part of an answer.
type MinimumRun struct {
	Overall *float64 `json:"overall"`
	PerTrip *float64 `json:"per_trip"`
}

// Method is part of an answer.
type Method struct {
	MeasuredFrom *string           `json:"measured_from"`
	MinimumRuns  *MinimumRun       `json:"minimum_runs"`
	Note         *string           `json:"note"`
	PositionGain *string           `json:"position_gain"`
	Thresholds   map[string]string `json:"thresholds"`
}

// DogPace is part of an answer.
type DogPace struct {
	Dog    *DogPaceDog  `json:"dog"`
	Pace   *DogPacePace `json:"pace"`
	ByTrip []ByTrip     `json:"by_trip"`
	Method *Method      `json:"method"`
}

// Overall is part of an answer.
type Overall struct {
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinPct   *float64 `json:"win_pct"`
	PlacePct *float64 `json:"place_pct"`
	FirstRun *string  `json:"first_run"`
	LastRun  *string  `json:"last_run"`
}

// ByDistance is part of an answer.
type ByDistance struct {
	DistanceM *int64   `json:"distance_m"`
	Runs      *int64   `json:"runs"`
	Wins      *int64   `json:"wins"`
	Places    *int64   `json:"places"`
	WinPct    *float64 `json:"win_pct"`
	PlacePct  *float64 `json:"place_pct"`
	BestTimeS *float64 `json:"best_time_s"`
	AvgTimeS  *float64 `json:"avg_time_s"`
}

// ByTrap is part of an answer.
type ByTrap struct {
	Trap     *int64   `json:"trap"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinPct   *float64 `json:"win_pct"`
	PlacePct *float64 `json:"place_pct"`
}

// ByTrack is part of an answer.
type ByTrack struct {
	Track    *string  `json:"track"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinPct   *float64 `json:"win_pct"`
	PlacePct *float64 `json:"place_pct"`
}

// DogStatsByGrade is part of an answer.
type DogStatsByGrade struct {
	Grade    *string  `json:"grade"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinPct   *float64 `json:"win_pct"`
	PlacePct *float64 `json:"place_pct"`
}

// ByGoing is part of an answer.
type ByGoing struct {
	Going       *string   `json:"going"`
	GoingValues []float64 `json:"going_values"`
	Runs        *int64    `json:"runs"`
	Wins        *int64    `json:"wins"`
	Places      *int64    `json:"places"`
	WinPct      *float64  `json:"win_pct"`
	PlacePct    *float64  `json:"place_pct"`
}

// ByTrainer is part of an answer.
type ByTrainer struct {
	Trainer   *TrainerRef `json:"trainer"`
	Runs      *int64      `json:"runs"`
	Wins      *int64      `json:"wins"`
	Places    *int64      `json:"places"`
	WinPct    *float64    `json:"win_pct"`
	PlacePct  *float64    `json:"place_pct"`
	AvgVsParS *float64    `json:"avg_vs_par_s"`
	FirstRun  *string     `json:"first_run"`
	LastRun   *string     `json:"last_run"`
	Note      *string     `json:"note"`
}

// DogStatsFilter is part of an answer.
type DogStatsFilter struct {
	TrackID   *int64  `json:"track_id"`
	DistanceM *int64  `json:"distance_m"`
	Grade     *string `json:"grade"`
	Trap      *int64  `json:"trap"`
	LastN     *int64  `json:"last_n"`
	DateFrom  *string `json:"date_from"`
	DateTo    *string `json:"date_to"`
	GroupBy   *string `json:"group_by"`
}

// Missing is part of an answer.
type Missing struct {
	Starts     *int64  `json:"starts"`
	NoPosition *int64  `json:"no_position"`
	NoTrap     *int64  `json:"no_trap"`
	NoGoing    *int64  `json:"no_going"`
	NoGrade    *int64  `json:"no_grade"`
	NoDistance *int64  `json:"no_distance"`
	Note       *string `json:"note"`
}

// DogStats is part of an answer.
type DogStats struct {
	DogID          *int64            `json:"dog_id"`
	Name           *string           `json:"name"`
	Overall        *Overall          `json:"overall"`
	ByDistance     []ByDistance      `json:"by_distance"`
	ByTrap         []ByTrap          `json:"by_trap"`
	ByTrack        []ByTrack         `json:"by_track"`
	ByGrade        []DogStatsByGrade `json:"by_grade"`
	ByGoing        []ByGoing         `json:"by_going"`
	ByTrainer      []ByTrainer       `json:"by_trainer"`
	Filter         *DogStatsFilter   `json:"filter"`
	Note           *string           `json:"note"`
	CalculatedAt   *string           `json:"calculated_at"`
	CalculatedFrom *string           `json:"calculated_from"`
	Missing        *Missing          `json:"missing"`
	ByPeriod       []StatsPeriod     `json:"by_period"`
	ByLight        interface{}       `json:"by_light"`
	ByRain         interface{}       `json:"by_rain"`
	ByComment      interface{}       `json:"by_comment"`
}

// TrainerFiguresByTrack is part of an answer.
type TrainerFiguresByTrack struct {
	Track   *string `json:"track"`
	Runners *int64  `json:"runners"`
	Wins    *int64  `json:"wins"`
}

// TrainerFigures is part of an answer.
type TrainerFigures struct {
	Runners12m *float64                `json:"runners_12m"`
	Wins12m    *float64                `json:"wins_12m"`
	WinPct12m  *float64                `json:"win_pct_12m"`
	ByTrack    []TrainerFiguresByTrack `json:"by_track"`
}

// Trainer is part of an answer.
type Trainer struct {
	TrainerID  *int64          `json:"trainer_id"`
	Name       *string         `json:"name"`
	Slug       *string         `json:"slug"`
	Regions    []string        `json:"regions"`
	Stats      *TrainerFigures `json:"stats"`
	MatchType  *string         `json:"match_type"`
	MatchScore *float64        `json:"match_score"`
}

// TrainerEntry is part of an answer.
type TrainerEntry struct {
	RaceID         *int64     `json:"race_id"`
	Track          *string    `json:"track"`
	Grade          *string    `json:"grade"`
	DistanceM      *int64     `json:"distance_m"`
	Trap           *int64     `json:"trap"`
	DogID          *int64     `json:"dog_id"`
	DogName        *string    `json:"dog_name"`
	ScheduledStart *LocalTime `json:"scheduled_start"`
}

// TrainerRun is part of an answer.
type TrainerRun struct {
	DogID             *int64         `json:"dog_id"`
	DogName           *string        `json:"dog_name"`
	RaceID            *int64         `json:"race_id"`
	DateLocal         *string        `json:"date_local"`
	Track             *string        `json:"track"`
	Grade             *string        `json:"grade"`
	DistanceM         *int64         `json:"distance_m"`
	Trap              *int64         `json:"trap"`
	Position          *int64         `json:"position"`
	RunnerStatus      *string        `json:"runner_status"`
	Btn               *Margin        `json:"btn"`
	SP                *StartingPrice `json:"sp"`
	SectionalS        *float64       `json:"sectional_s"`
	RunTimeS          *float64       `json:"run_time_s"`
	WeightKG          *float64       `json:"weight_kg"`
	SectionalPosition *int64         `json:"sectional_position"`
}

// TrainerStatsByGrade is part of an answer.
type TrainerStatsByGrade struct {
	Grade    *string  `json:"grade"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinPct   *float64 `json:"win_pct"`
	PlacePct *float64 `json:"place_pct"`
}

// TrainerStats is part of an answer.
type TrainerStats struct {
	TrainerID      *int64                `json:"trainer_id"`
	Name           *string               `json:"name"`
	WindowMonths   *int64                `json:"window_months"`
	TrackID        *int64                `json:"track_id"`
	Overall        *Overall              `json:"overall"`
	ByTrack        []ByTrack             `json:"by_track"`
	ByDistance     []ByDistance          `json:"by_distance"`
	ByGoing        []ByGoing             `json:"by_going"`
	ByTrap         []ByTrap              `json:"by_trap"`
	ByGrade        []TrainerStatsByGrade `json:"by_grade"`
	CalculatedAt   *string               `json:"calculated_at"`
	CalculatedFrom *string               `json:"calculated_from"`
	Missing        *Missing              `json:"missing"`
	ByPeriod       []StatsPeriod         `json:"by_period"`
	Filter         *DogStatsFilter       `json:"filter"`
}

// OwnerDog is part of an answer.
type OwnerDog struct {
	DogID *int64  `json:"dog_id"`
	Name  *string `json:"name"`
}

// Owner is part of an answer.
type Owner struct {
	OwnerID *int64     `json:"owner_id"`
	Name    *string    `json:"name"`
	Slug    *string    `json:"slug"`
	Dogs    []OwnerDog `json:"dogs"`
}

// OwnerStatsByTrainer is part of an answer.
type OwnerStatsByTrainer struct {
	Trainer  *string  `json:"trainer"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinPct   *float64 `json:"win_pct"`
	PlacePct *float64 `json:"place_pct"`
}

// OwnerStatsByGrade is part of an answer.
type OwnerStatsByGrade struct {
	Grade    *string  `json:"grade"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinPct   *float64 `json:"win_pct"`
	PlacePct *float64 `json:"place_pct"`
}

// OwnerStats is part of an answer.
type OwnerStats struct {
	OwnerID        *int64                `json:"owner_id"`
	Name           *string               `json:"name"`
	WindowMonths   *int64                `json:"window_months"`
	TrackID        *int64                `json:"track_id"`
	Overall        *Overall              `json:"overall"`
	ByTrainer      []OwnerStatsByTrainer `json:"by_trainer"`
	ByTrack        []ByTrack             `json:"by_track"`
	ByDistance     []ByDistance          `json:"by_distance"`
	ByGoing        []ByGoing             `json:"by_going"`
	ByTrap         []ByTrap              `json:"by_trap"`
	ByGrade        []OwnerStatsByGrade   `json:"by_grade"`
	CalculatedAt   *string               `json:"calculated_at"`
	CalculatedFrom *string               `json:"calculated_from"`
	Missing        *Missing              `json:"missing"`
}

// Coordinates is part of an answer.
type Coordinates struct {
	Latitude  *float64 `json:"latitude"`
	Longitude *float64 `json:"longitude"`
	Of        *string  `json:"of"`
}

// Track is part of an answer.
type Track struct {
	TrackID     *int64       `json:"track_id"`
	Name        *string      `json:"name"`
	Slug        *string      `json:"slug"`
	Region      *string      `json:"region"`
	Timezone    *string      `json:"timezone"`
	Active      *bool        `json:"active"`
	Distances   []float64    `json:"distances"`
	Coordinates *Coordinates `json:"coordinates"`
	Grades      []string     `json:"grades"`
}

// TrapStat is part of an answer.
type TrapStat struct {
	DistanceM *int64 `json:"distance_m"`
	Races     *int64 `json:"races"`
	Traps     []Trap `json:"traps"`
}

// Record is part of an answer.
type Record struct {
	DistanceM *int64   `json:"distance_m"`
	TimeS     *float64 `json:"time_s"`
	DogID     *int64   `json:"dog_id"`
	DogName   *string  `json:"dog_name"`
	DateLocal *string  `json:"date_local"`
}

// TrackStats is part of an answer.
type TrackStats struct {
	TrackID   *int64     `json:"track_id"`
	Name      *string    `json:"name"`
	TrapStats []TrapStat `json:"trap_stats"`
	Records   []Record   `json:"records"`
}

// Parent is part of an answer.
type Parent struct {
	SireID           *int64   `json:"sire_id"`
	Name             *string  `json:"name"`
	Offspring        *int64   `json:"offspring"`
	ActiveOffspring  *int64   `json:"active_offspring"`
	FirstRun         *string  `json:"first_run"`
	LastRun          *string  `json:"last_run"`
	Runs             *int64   `json:"runs"`
	Wins             *int64   `json:"wins"`
	WinPct           *float64 `json:"win_pct"`
	Places           *int64   `json:"places"`
	PlacePct         *float64 `json:"place_pct"`
	PricedRuns       *int64   `json:"priced_runs"`
	PricedWins       *int64   `json:"priced_wins"`
	ExpectedWins     *float64 `json:"expected_wins"`
	ActualVsExpected *float64 `json:"actual_vs_expected"`
	TimedRuns        *int64   `json:"timed_runs"`
	EarlyPacePct     *float64 `json:"early_pace_pct"`
	DebutRuns        *int64   `json:"debut_runs"`
	DebutWins        *int64   `json:"debut_wins"`
	DebutWinPct      *float64 `json:"debut_win_pct"`
	DamID            *int64   `json:"dam_id"`
}

// ParentStatsOverall is part of an answer.
type ParentStatsOverall struct {
	Runs             *int64   `json:"runs"`
	Wins             *int64   `json:"wins"`
	WinPct           *float64 `json:"win_pct"`
	Places           *int64   `json:"places"`
	PlacePct         *float64 `json:"place_pct"`
	PricedRuns       *int64   `json:"priced_runs"`
	PricedWins       *int64   `json:"priced_wins"`
	ExpectedWins     *float64 `json:"expected_wins"`
	ActualVsExpected *float64 `json:"actual_vs_expected"`
	TimedRuns        *int64   `json:"timed_runs"`
	EarlyPacePct     *float64 `json:"early_pace_pct"`
	DebutRuns        *int64   `json:"debut_runs"`
	DebutWins        *int64   `json:"debut_wins"`
	DebutWinPct      *float64 `json:"debut_win_pct"`
}

// ByRegion is part of an answer.
type ByRegion struct {
	Region           *string  `json:"region"`
	Runs             *int64   `json:"runs"`
	Wins             *int64   `json:"wins"`
	WinPct           *float64 `json:"win_pct"`
	Places           *int64   `json:"places"`
	PlacePct         *float64 `json:"place_pct"`
	PricedRuns       *int64   `json:"priced_runs"`
	PricedWins       *int64   `json:"priced_wins"`
	ExpectedWins     *float64 `json:"expected_wins"`
	ActualVsExpected *float64 `json:"actual_vs_expected"`
	TimedRuns        *int64   `json:"timed_runs"`
	EarlyPacePct     *float64 `json:"early_pace_pct"`
	DebutRuns        *int64   `json:"debut_runs"`
	DebutWins        *int64   `json:"debut_wins"`
	DebutWinPct      *float64 `json:"debut_win_pct"`
}

// ParentStatsByDistance is part of an answer.
type ParentStatsByDistance struct {
	Band             *string  `json:"band"`
	Metres           *string  `json:"metres"`
	Runs             *int64   `json:"runs"`
	Wins             *int64   `json:"wins"`
	WinPct           *float64 `json:"win_pct"`
	Places           *int64   `json:"places"`
	PlacePct         *float64 `json:"place_pct"`
	PricedRuns       *int64   `json:"priced_runs"`
	PricedWins       *int64   `json:"priced_wins"`
	ExpectedWins     *float64 `json:"expected_wins"`
	ActualVsExpected *float64 `json:"actual_vs_expected"`
	TimedRuns        *int64   `json:"timed_runs"`
	EarlyPacePct     *float64 `json:"early_pace_pct"`
	DebutRuns        *int64   `json:"debut_runs"`
	DebutWins        *int64   `json:"debut_wins"`
	DebutWinPct      *float64 `json:"debut_win_pct"`
}

// ParentStatsByTrap is part of an answer.
type ParentStatsByTrap struct {
	Traps            *string  `json:"traps"`
	Runs             *int64   `json:"runs"`
	Wins             *int64   `json:"wins"`
	WinPct           *float64 `json:"win_pct"`
	Places           *int64   `json:"places"`
	PlacePct         *float64 `json:"place_pct"`
	PricedRuns       *int64   `json:"priced_runs"`
	PricedWins       *int64   `json:"priced_wins"`
	ExpectedWins     *float64 `json:"expected_wins"`
	ActualVsExpected *float64 `json:"actual_vs_expected"`
	TimedRuns        *int64   `json:"timed_runs"`
	EarlyPacePct     *float64 `json:"early_pace_pct"`
	DebutRuns        *int64   `json:"debut_runs"`
	DebutWins        *int64   `json:"debut_wins"`
	DebutWinPct      *float64 `json:"debut_win_pct"`
}

// ByAge is part of an answer.
type ByAge struct {
	Age              *string  `json:"age"`
	Label            *string  `json:"label"`
	Runs             *int64   `json:"runs"`
	Wins             *int64   `json:"wins"`
	WinPct           *float64 `json:"win_pct"`
	Places           *int64   `json:"places"`
	PlacePct         *float64 `json:"place_pct"`
	PricedRuns       *int64   `json:"priced_runs"`
	PricedWins       *int64   `json:"priced_wins"`
	ExpectedWins     *float64 `json:"expected_wins"`
	ActualVsExpected *float64 `json:"actual_vs_expected"`
	TimedRuns        *int64   `json:"timed_runs"`
	EarlyPacePct     *float64 `json:"early_pace_pct"`
	DebutRuns        *int64   `json:"debut_runs"`
	DebutWins        *int64   `json:"debut_wins"`
	DebutWinPct      *float64 `json:"debut_win_pct"`
}

// ParentStatsByTrack is part of an answer.
type ParentStatsByTrack struct {
	Track            *string  `json:"track"`
	Runs             *int64   `json:"runs"`
	Wins             *int64   `json:"wins"`
	WinPct           *float64 `json:"win_pct"`
	Places           *int64   `json:"places"`
	PlacePct         *float64 `json:"place_pct"`
	PricedRuns       *int64   `json:"priced_runs"`
	PricedWins       *int64   `json:"priced_wins"`
	ExpectedWins     *float64 `json:"expected_wins"`
	ActualVsExpected *float64 `json:"actual_vs_expected"`
	TimedRuns        *int64   `json:"timed_runs"`
	EarlyPacePct     *float64 `json:"early_pace_pct"`
	DebutRuns        *int64   `json:"debut_runs"`
	DebutWins        *int64   `json:"debut_wins"`
	DebutWinPct      *float64 `json:"debut_win_pct"`
}

// TopOffspring is part of an answer.
type TopOffspring struct {
	DogID    *int64   `json:"dog_id"`
	Name     *string  `json:"name"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	WinPct   *float64 `json:"win_pct"`
	Places   *int64   `json:"places"`
	FirstRun *string  `json:"first_run"`
	LastRun  *string  `json:"last_run"`
}

// ParentStatsMissing is part of an answer.
type ParentStatsMissing struct {
	OffspringHeld    *float64 `json:"offspring_held"`
	OffspringUnraced *float64 `json:"offspring_unraced"`
	Note             *string  `json:"note"`
}

// ParentStats is part of an answer.
type ParentStats struct {
	SireID          *int64                  `json:"sire_id"`
	Name            *string                 `json:"name"`
	Kind            *string                 `json:"kind"`
	Offspring       *int64                  `json:"offspring"`
	ActiveOffspring *int64                  `json:"active_offspring"`
	FirstRun        *string                 `json:"first_run"`
	LastRun         *string                 `json:"last_run"`
	Overall         *ParentStatsOverall     `json:"overall"`
	ByRegion        []ByRegion              `json:"by_region"`
	ByDistance      []ParentStatsByDistance `json:"by_distance"`
	ByTrap          []ParentStatsByTrap     `json:"by_trap"`
	ByAge           []ByAge                 `json:"by_age"`
	ByTrack         []ParentStatsByTrack    `json:"by_track"`
	TopOffspring    []TopOffspring          `json:"top_offspring"`
	CalculatedAt    *string                 `json:"calculated_at"`
	CalculatedFrom  *string                 `json:"calculated_from"`
	Missing         *ParentStatsMissing     `json:"missing"`
	DamID           *int64                  `json:"dam_id"`
}

// ProgenyCareer is part of an answer.
type ProgenyCareer struct {
	TotalRaces *int64   `json:"total_races"`
	TotalWins  *int64   `json:"total_wins"`
	WinPct     *float64 `json:"win_pct"`
}

// Progeny is part of an answer.
type Progeny struct {
	DogID  *int64         `json:"dog_id"`
	Name   *string        `json:"name"`
	Dam    *string        `json:"dam"`
	Career *ProgenyCareer `json:"career"`
	Sire   *string        `json:"sire"`
}

// Delay24h is part of an answer.
type Delay24h struct {
	MedianS *float64 `json:"median_s"`
	P95S    *float64 `json:"p95_s"`
}

// Region is part of an answer.
type Region struct {
	Region               *string   `json:"region"`
	LastSync             *string   `json:"last_sync"`
	RacesAwaitingResults *float64  `json:"races_awaiting_results"`
	Delay24h             *Delay24h `json:"delay_24h"`
}

// Status is part of an answer.
type Status struct {
	Regions []Region `json:"regions"`
}

// NotCarried is part of an answer.
type NotCarried struct {
	Venues *float64 `json:"venues"`
	Listed *float64 `json:"listed"`
}

// CoverageRegion is part of an answer.
type CoverageRegion struct {
	Region     *string     `json:"region"`
	Checked    *bool       `json:"checked"`
	Tracks     *float64    `json:"tracks"`
	Carded     *float64    `json:"carded"`
	Run        *float64    `json:"run"`
	Resulted   *float64    `json:"resulted"`
	Abandoned  *float64    `json:"abandoned"`
	Pending    *float64    `json:"pending"`
	Listed     *float64    `json:"listed"`
	Missing    *float64    `json:"missing"`
	Unlisted   *float64    `json:"unlisted"`
	BeforeList *float64    `json:"before_list"`
	NotCarried *NotCarried `json:"not_carried"`
}

// CoverageTrack is part of an answer.
type CoverageTrack struct {
	TrackID    *int64   `json:"track_id"`
	Name       *string  `json:"name"`
	Region     *string  `json:"region"`
	Carried    *bool    `json:"carried"`
	Carded     *float64 `json:"carded"`
	Run        *float64 `json:"run"`
	Resulted   *float64 `json:"resulted"`
	Abandoned  *float64 `json:"abandoned"`
	Pending    *float64 `json:"pending"`
	Checked    *bool    `json:"checked"`
	Listed     *float64 `json:"listed"`
	Missing    *float64 `json:"missing"`
	Unlisted   *float64 `json:"unlisted"`
	BeforeList *float64 `json:"before_list"`
}

// Coverage is part of an answer.
type Coverage struct {
	Date    *string          `json:"date"`
	Regions []CoverageRegion `json:"regions"`
	Tracks  []CoverageTrack  `json:"tracks"`
}

// Minute is part of an answer.
type Minute struct {
	Used   *int64  `json:"used"`
	Limit  *int64  `json:"limit"`
	Resets *string `json:"resets"`
}

// Today is part of an answer.
type Today struct {
	Used *int64 `json:"used"`
}

// Month is part of an answer.
type Month struct {
	Used   *int64  `json:"used"`
	Limit  *int64  `json:"limit"`
	Resets *string `json:"resets"`
}

// Usage is part of an answer.
type Usage struct {
	KeyPrefix *string `json:"key_prefix"`
	Plan      *string `json:"plan"`
	Minute    *Minute `json:"minute"`
	Today     *Today  `json:"today"`
	Month     *Month  `json:"month"`
}

// ComputedUtc is part of an answer.
type ComputedUtc struct {
	UTC   *string `json:"utc"`
	Local *string `json:"local"`
}

// Entitie is part of an answer.
type Entitie struct {
	Name   *string `json:"name"`
	Count  *int64  `json:"count"`
	Serves *string `json:"serves"`
	Note   *string `json:"note"`
}

// TotalCoverage is part of an answer.
type TotalCoverage struct {
	WithSP         *int64 `json:"with_sp"`
	WithBetfair    *int64 `json:"with_betfair"`
	WithSectionals *int64 `json:"with_sectionals"`
}

// Total is part of an answer.
type Total struct {
	Races     *int64         `json:"races"`
	Runners   *int64         `json:"runners"`
	FirstRace *string        `json:"first_race"`
	LastRace  *string        `json:"last_race"`
	Coverage  *TotalCoverage `json:"coverage"`
}

// ArchiveTrackCoverage is part of an answer.
type ArchiveTrackCoverage struct {
	WithSP         *int64 `json:"with_sp"`
	WithBetfair    *int64 `json:"with_betfair"`
	WithSectionals *int64 `json:"with_sectionals"`
}

// Distance is part of an answer.
type Distance struct {
	DistanceM   *int64 `json:"distance_m"`
	Races       *int64 `json:"races"`
	WithBetfair *int64 `json:"with_betfair"`
}

// ArchiveTrack is part of an answer.
type ArchiveTrack struct {
	TrackID   *int64                `json:"track_id"`
	Name      *string               `json:"name"`
	Region    *string               `json:"region"`
	Races     *int64                `json:"races"`
	Runners   *int64                `json:"runners"`
	FirstRace *string               `json:"first_race"`
	LastRace  *string               `json:"last_race"`
	Coverage  *ArchiveTrackCoverage `json:"coverage"`
	Distances []Distance            `json:"distances"`
}

// Archive is part of an answer.
type Archive struct {
	ComputedUTC *ComputedUtc   `json:"computed_utc"`
	Entities    []Entitie      `json:"entities"`
	Totals      *Total         `json:"totals"`
	Tracks      []ArchiveTrack `json:"tracks"`
	Fields      []ArchiveField `json:"fields"`
	RaceCounts  interface{}    `json:"race_counts"`
}

// ReferenceRegion is part of an answer.
type ReferenceRegion struct {
	Code *string `json:"code"`
	Name *string `json:"name"`
}

// Reference is part of an answer.
type Reference struct {
	Regions        []ReferenceRegion `json:"regions"`
	RaceStatuses   []string          `json:"race_statuses"`
	RunnerStatuses []string          `json:"runner_statuses"`
}

// DogName is part of an answer.
type DogName struct {
	DogID   *int64  `json:"dog_id"`
	DogName *string `json:"dog_name"`
}

// ChangedPosition is part of an answer.
type ChangedPosition struct {
	Position   *int64   `json:"position"`
	Trap       *int64   `json:"trap"`
	DogID      *int64   `json:"dog_id"`
	RunTimeS   *float64 `json:"run_time_s"`
	SectionalS *float64 `json:"sectional_s"`
}

// RaceChange is part of an answer.
type RaceChange struct {
	At                   *string           `json:"at"`
	Type                 *string           `json:"type"`
	Trap                 *int64            `json:"trap"`
	PreviousTrap         *int64            `json:"previous_trap"`
	DogID                *int64            `json:"dog_id"`
	DogName              *string           `json:"dog_name"`
	ReplacedBy           *DogName          `json:"replaced_by"`
	Replaces             *DogName          `json:"replaces"`
	ResultStatus         *string           `json:"result_status"`
	PreviousResultStatus *string           `json:"previous_result_status"`
	ChangedFields        []string          `json:"changed_fields"`
	Positions            []ChangedPosition `json:"positions"`
}

// NextTimeOut is part of an answer.
type NextTimeOut struct {
	Finished    *int64   `json:"finished"`
	RunAgain    *int64   `json:"run_again"`
	NotYetRun   *int64   `json:"not_yet_run"`
	Won         *int64   `json:"won"`
	WinPct      *float64 `json:"win_pct"`
	UsualWon    *float64 `json:"usual_won"`
	UsualWinPct *float64 `json:"usual_win_pct"`
}

// NextRunsComparedWith is part of an answer.
type NextRunsComparedWith struct {
	Region        *string     `json:"region"`
	Grade         *string     `json:"grade"`
	DistanceFromM *int64      `json:"distance_from_m"`
	DistanceToM   *int64      `json:"distance_to_m"`
	FromMonth     *string     `json:"from_month"`
	ToMonth       *string     `json:"to_month"`
	NextRuns      *int64      `json:"next_runs"`
	Widened       interface{} `json:"widened"`
}

// NextRun is part of an answer.
type NextRun struct {
	RaceID       *int64      `json:"race_id"`
	DateLocal    *string     `json:"date_local"`
	Region       *string     `json:"region"`
	Track        interface{} `json:"track"`
	Grade        *string     `json:"grade"`
	DistanceM    *int64      `json:"distance_m"`
	Runners      *int64      `json:"runners"`
	Position     *int64      `json:"position"`
	RunnerStatus *string     `json:"runner_status"`
}

// NextRunsRunner is part of an answer.
type NextRunsRunner struct {
	Position *int64    `json:"position"`
	Trap     *int64    `json:"trap"`
	DogID    *int64    `json:"dog_id"`
	DogName  *string   `json:"dog_name"`
	RunAgain *int64    `json:"run_again"`
	NextRuns []NextRun `json:"next_runs"`
}

// RaceNextRuns is part of an answer.
type RaceNextRuns struct {
	RaceID       *int64                `json:"race_id"`
	Region       *string               `json:"region"`
	Track        *TrackRef             `json:"track"`
	DateLocal    *string               `json:"date_local"`
	Grade        *string               `json:"grade"`
	DistanceM    *int64                `json:"distance_m"`
	SoFar        interface{}           `json:"so_far"`
	Verdict      *string               `json:"verdict"`
	NextTimeOut  *NextTimeOut          `json:"next_time_out"`
	ComparedWith *NextRunsComparedWith `json:"compared_with"`
	Runners      []NextRunsRunner      `json:"runners"`
}

// PriceReading is part of an answer.
type PriceReading struct {
	ReadAt           *string  `json:"read_at"`
	SecondsBeforeOff *float64 `json:"seconds_before_off"`
	BackPrice        *float64 `json:"back_price"`
	LayPrice         *float64 `json:"lay_price"`
}

// MarketHistoryRunner is part of an answer.
type MarketHistoryRunner struct {
	DogID   *int64         `json:"dog_id"`
	DogName *string        `json:"dog_name"`
	Trap    *int64         `json:"trap"`
	Prices  []PriceReading `json:"prices"`
}

// RaceMarketHistory is part of an answer.
type RaceMarketHistory struct {
	RaceID         *int64                `json:"race_id"`
	ScheduledStart *LocalTime            `json:"scheduled_start"`
	Off            *Off                  `json:"off"`
	Runners        []MarketHistoryRunner `json:"runners"`
}

// CurrentMarketRunner is part of an answer.
type CurrentMarketRunner struct {
	Trap       *int64   `json:"trap"`
	DogID      *int64   `json:"dog_id"`
	DogName    *string  `json:"dog_name"`
	BackPrice  *float64 `json:"back_price"`
	LayPrice   *float64 `json:"lay_price"`
	LastUpdate *string  `json:"last_update"`
}

// CurrentMarket is part of an answer.
type CurrentMarket struct {
	RaceID         *int64                `json:"race_id"`
	Track          *TrackRef             `json:"track"`
	RaceNumber     *int64                `json:"race_number"`
	ScheduledStart *LocalTime            `json:"scheduled_start"`
	Status         *string               `json:"status"`
	Runners        []CurrentMarketRunner `json:"runners"`
}

// TrapHistoryPeriod is part of an answer.
type TrapHistoryPeriod struct {
	From  *string `json:"from"`
	To    *string `json:"to"`
	Races *int64  `json:"races"`
}

// TrapHistoryFigures is part of an answer.
type TrapHistoryFigures struct {
	Ran            *int64   `json:"ran"`
	Won            *int64   `json:"won"`
	Expected       *float64 `json:"expected"`
	WonWhenRanPct  *float64 `json:"won_when_ran_pct"`
	EvenWhenRanPct *float64 `json:"even_when_ran_pct"`
}

// TrapHistoryTrap is part of an answer.
type TrapHistoryTrap struct {
	Trap      *int64              `json:"trap"`
	Verdict   *string             `json:"verdict"`
	Direction *string             `json:"direction"`
	ChancePct *float64            `json:"chance_pct"`
	Recent    *TrapHistoryFigures `json:"recent"`
	Before    *TrapHistoryFigures `json:"before"`
}

// TrapHistoryMonthTrap is part of an answer.
type TrapHistoryMonthTrap struct {
	Trap     *int64   `json:"trap"`
	Ran      *int64   `json:"ran"`
	Won      *int64   `json:"won"`
	Expected *float64 `json:"expected"`
}

// TrapHistoryMonth is part of an answer.
type TrapHistoryMonth struct {
	Month *string                `json:"month"`
	Races *int64                 `json:"races"`
	Traps []TrapHistoryMonthTrap `json:"traps"`
}

// TrapHistory is part of an answer.
type TrapHistory struct {
	TrackID   *int64             `json:"track_id"`
	Name      *string            `json:"name"`
	Region    *string            `json:"region"`
	DistanceM *int64             `json:"distance_m"`
	Verdict   *string            `json:"verdict"`
	Answer    *string            `json:"answer"`
	Note      *string            `json:"note"`
	Recent    *TrapHistoryPeriod `json:"recent"`
	Before    *TrapHistoryPeriod `json:"before"`
	Traps     []TrapHistoryTrap  `json:"traps"`
	Months    []TrapHistoryMonth `json:"months"`
}

// AnyChange is part of an answer.
type AnyChange struct {
	At                   *string           `json:"at"`
	Type                 *string           `json:"type"`
	RaceID               *int64            `json:"race_id"`
	Track                *TrackRef         `json:"track"`
	RaceNumber           *int64            `json:"race_number"`
	ScheduledStart       *string           `json:"scheduled_start"`
	Trap                 *int64            `json:"trap"`
	PreviousTrap         *int64            `json:"previous_trap"`
	DogID                *int64            `json:"dog_id"`
	DogName              *string           `json:"dog_name"`
	ReplacedBy           *DogName          `json:"replaced_by"`
	Replaces             *DogName          `json:"replaces"`
	ResultStatus         *string           `json:"result_status"`
	PreviousResultStatus *string           `json:"previous_result_status"`
	ChangedFields        []string          `json:"changed_fields"`
	Positions            []ChangedPosition `json:"positions"`
}

// EventRunner is part of an answer.
type EventRunner struct {
	DogID        *int64  `json:"dog_id"`
	DogName      *string `json:"dog_name"`
	Trap         *int64  `json:"trap"`
	RunnerStatus *string `json:"runner_status"`
	TrainerID    *int64  `json:"trainer_id"`
}

// Event is part of an answer.
type Event struct {
	EventID              *string           `json:"event_id"`
	Event                *string           `json:"event"`
	Channel              *string           `json:"channel"`
	RaceID               *int64            `json:"race_id"`
	Track                *string           `json:"track"`
	Status               *string           `json:"status"`
	PreviousStatus       *string           `json:"previous_status"`
	ScheduledStart       *string           `json:"scheduled_start"`
	Ts                   *string           `json:"ts"`
	ResultsDelayS        *int64            `json:"results_delay_s"`
	ResultStatus         *string           `json:"result_status"`
	PreviousResultStatus *string           `json:"previous_result_status"`
	ChangedFields        []string          `json:"changed_fields"`
	Positions            []ChangedPosition `json:"positions"`
	FieldSize            *int64            `json:"field_size"`
	New                  *bool             `json:"new"`
	Runners              []EventRunner     `json:"runners"`
}

// Correction is part of an answer.
type Correction struct {
	CorrectedAt   *string  `json:"corrected_at"`
	Type          *string  `json:"type"`
	RaceID        *int64   `json:"race_id"`
	RaceDate      *string  `json:"race_date"`
	Region        *string  `json:"region"`
	TrackID       *int64   `json:"track_id"`
	DogID         *int64   `json:"dog_id"`
	OldDogID      *int64   `json:"old_dog_id"`
	NewDogID      *int64   `json:"new_dog_id"`
	KeptRaceID    *int64   `json:"kept_race_id"`
	ChangedFields []string `json:"changed_fields"`
	Reason        *string  `json:"reason"`
}

// LeaderboardRow is part of an answer.
type LeaderboardRow struct {
	Rank      *int64   `json:"rank"`
	TrainerID *int64   `json:"trainer_id"`
	OwnerID   *int64   `json:"owner_id"`
	DogID     *int64   `json:"dog_id"`
	Name      *string  `json:"name"`
	Runs      *int64   `json:"runs"`
	Wins      *int64   `json:"wins"`
	Places    *int64   `json:"places"`
	WinRate   *float64 `json:"win_rate"`
}

// DogMatch is part of an answer.
type DogMatch struct {
	DogID     *int64   `json:"dog_id"`
	Name      *string  `json:"name"`
	Born      *string  `json:"born"`
	Sex       *string  `json:"sex"`
	Sire      *string  `json:"sire"`
	Dam       *string  `json:"dam"`
	Regions   []string `json:"regions"`
	FirstRun  *string  `json:"first_run"`
	LastRun   *string  `json:"last_run"`
	MatchedOn []string `json:"matched_on"`
	Confirmed *bool    `json:"confirmed"`
}

// DogIdentity is part of an answer.
type DogIdentity struct {
	DogID           *int64     `json:"dog_id"`
	Name            *string    `json:"name"`
	Born            *string    `json:"born"`
	Sex             *string    `json:"sex"`
	Sire            *string    `json:"sire"`
	Dam             *string    `json:"dam"`
	Regions         []string   `json:"regions"`
	FirstRun        *string    `json:"first_run"`
	LastRun         *string    `json:"last_run"`
	JoinedDogIds    []int64    `json:"joined_dog_ids"`
	PossibleMatches []DogMatch `json:"possible_matches"`
}

// StandardTime is part of an answer.
type StandardTime struct {
	DistanceM               *int64   `json:"distance_m"`
	Grade                   *string  `json:"grade"`
	RaceType                *string  `json:"race_type"`
	Races                   *int64   `json:"races"`
	RacesWithTime           *int64   `json:"races_with_time"`
	MedianWinningTimeS      *float64 `json:"median_winning_time_s"`
	LowerQuartileS          *float64 `json:"lower_quartile_s"`
	UpperQuartileS          *float64 `json:"upper_quartile_s"`
	MedianSectionalS        *float64 `json:"median_sectional_s"`
	SectionalLowerQuartileS *float64 `json:"sectional_lower_quartile_s"`
	SectionalUpperQuartileS *float64 `json:"sectional_upper_quartile_s"`
	Runners                 *int64   `json:"runners"`
	RunnersWithSectional    *int64   `json:"runners_with_sectional"`
	SectionalCoveragePct    *float64 `json:"sectional_coverage_pct"`
}

// FastestRun is part of an answer.
type FastestRun struct {
	Rank          *int64   `json:"rank"`
	DogID         *int64   `json:"dog_id"`
	DogName       *string  `json:"dog_name"`
	RunTimeS      *float64 `json:"run_time_s"`
	AdjustedTimeS *float64 `json:"adjusted_time_s"`
	SectionalS    *float64 `json:"sectional_s"`
	Going         *string  `json:"going"`
	Grade         *string  `json:"grade"`
	RaceID        *int64   `json:"race_id"`
	Date          *string  `json:"date"`
}

// WeatherBand is part of an answer.
type WeatherBand struct {
	Band     *string  `json:"band"`
	ChangeS  *float64 `json:"change_s"`
	LowS     *float64 `json:"low_s"`
	HighS    *float64 `json:"high_s"`
	Clear    *bool    `json:"clear"`
	Runs     *int64   `json:"runs"`
	Races    *int64   `json:"races"`
	Meetings *int64   `json:"meetings"`
}

// WeatherEffect is part of an answer.
type WeatherEffect struct {
	TrackID     *int64        `json:"track_id"`
	Name        *string       `json:"name"`
	Region      *string       `json:"region"`
	DistanceM   *int64        `json:"distance_m"`
	Verdict     *string       `json:"verdict"`
	Answer      *string       `json:"answer"`
	From        *string       `json:"from"`
	To          *string       `json:"to"`
	Runs        *int64        `json:"runs"`
	Races       *int64        `json:"races"`
	Meetings    *int64        `json:"meetings"`
	Rain        []WeatherBand `json:"rain"`
	Wind        []WeatherBand `json:"wind"`
	Temperature []WeatherBand `json:"temperature"`
	Tested      interface{}   `json:"tested"`
	Note        *string       `json:"note"`
}

// WhyEmpty is part of an answer.
type WhyEmpty struct {
	Code *string `json:"code"`
	Text *string `json:"text"`
}

// FieldCompleteness is part of an answer.
type FieldCompleteness struct {
	Region           *string     `json:"region"`
	TrackID          *int64      `json:"track_id"`
	TrackName        *string     `json:"track_name"`
	DistanceM        *int64      `json:"distance_m"`
	Year             *int64      `json:"year"`
	Field            *string     `json:"field"`
	Races            *int64      `json:"races"`
	PlacedRunners    *int64      `json:"placed_runners"`
	RunnersWithValue *int64      `json:"runners_with_value"`
	ShareFilled      *float64    `json:"share_filled"`
	Years            interface{} `json:"years"`
	LowestShare      *float64    `json:"lowest_share"`
	LowestYear       *int64      `json:"lowest_year"`
	WhyEmpty         *WhyEmpty   `json:"why_empty"`
	CountedUtc       *string     `json:"counted_utc"`
}

// FAQAnswer is part of an answer.
type FAQAnswer struct {
	ID        *string `json:"id"`
	Group     *string `json:"group"`
	Question  *string `json:"question"`
	Answer    *string `json:"answer"`
	Url       *string `json:"url"`
	UpdatedAt *string `json:"updated_at"`
}

// PriceAt is part of an answer.
type PriceAt struct {
	BackPrice        *float64 `json:"back_price"`
	LayPrice         *float64 `json:"lay_price"`
	ReadAt           *string  `json:"read_at"`
	SecondsBeforeOff *float64 `json:"seconds_before_off"`
}

// DeclaredRunner is part of an answer.
type DeclaredRunner struct {
	DogID         *int64         `json:"dog_id"`
	DogName       *string        `json:"dog_name"`
	Trap          *int64         `json:"trap"`
	Rug           *int64         `json:"rug"`
	RunnerStatus  *string        `json:"runner_status"`
	Position      *int64         `json:"position"`
	Btn           *Margin        `json:"btn"`
	RunTimeS      *float64       `json:"run_time_s"`
	AdjustedTimeS *float64       `json:"adjusted_time_s"`
	SectionalS    *float64       `json:"sectional_s"`
	SP            *StartingPrice `json:"sp"`
	WeightKg      *float64       `json:"weight_kg"`
	Trainer       *TrainerRef    `json:"trainer"`
	PriceAt       *PriceAt       `json:"price_at"`
}

// StatsPeriod is part of an answer.
type StatsPeriod struct {
	Period   *string  `json:"period"`
	Runs     *int64   `json:"runs"`
	Wins     *int64   `json:"wins"`
	Places   *int64   `json:"places"`
	WinRate  *float64 `json:"win_rate"`
	FirstRun *string  `json:"first_run"`
	LastRun  *string  `json:"last_run"`
}

// ArchiveField is part of an answer.
type ArchiveField struct {
	Region     *string `json:"region"`
	Field      *string `json:"field"`
	FirstDate  *string `json:"first_date"`
	MostlyFrom *int64  `json:"mostly_from"`
}
