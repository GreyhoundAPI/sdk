// Type definitions for @greyhoundapi/sdk 2.2.0
// Generated from the same endpoint list as the documentation.

export interface GreyhoundAPIOptions {
  /** Your API key. */
  apiKey: string;
  /** Override the API's address. Defaults to https://api.greyhoundapi.com/v1 */
  baseUrl?: string;
  /** Your own fetch, for testing. */
  fetch?: typeof fetch;
  /** Milliseconds to wait for an answer. Defaults to 30000. */
  timeout?: number;
  /** Tries again after a dropped connection, a 5xx answer or the per-minute limit. Defaults to 2; 0 never waits. */
  maxRetries?: number;
  /** The longest pause before one retry, in milliseconds. Defaults to 60000. */
  maxWait?: number;
}

export type RegionCode = "GB" | "AU" | "IE";
export type Id = number | string;
/** One id or up to 50, as a list or as text joined with dashes. */
export type Ids = Id | ReadonlyArray<Id>;
export type Params = { [name: string]: any };

/** The per-minute allowance, as the last answer gave it. */
export interface RateLimit { limit: number | null; remaining: number | null; reset: string | null }

export interface Envelope<T = any> { meta: Meta; data: T }

export class GreyhoundAPIError extends Error {
  name: "GreyhoundAPIError";
  /** The HTTP status, or undefined when nothing answered. */
  status?: number;
  /** The API's own code, such as "not_found", or "network_error". */
  code?: string;
  requestId?: string;
  details?: any;
}

// ---- answers: any field can be null when the figure is not known ----

export interface Meta {
  request_id?: string | null;
  data_as_of?: string | null;
  count?: number | null;
  next_cursor?: string | null;
  page?: number | null;
  per_page?: number | null;
  total?: number | null;
  total_pages?: number | null;
  next_page?: number | null;
  prev_page?: number | null;
  unresolved?: any | null;
  by?: string | null;
  span?: string | null;
  region?: string | null;
  track?: string | null;
  distance_m?: number | null;
  races?: number | null;
  from?: string | null;
  to?: string | null;
  sample?: any | null;
  built_at?: string | null;
  counted?: string | null;
  date_from?: string | null;
  date_to?: string | null;
  filter?: any | null;
  coverage?: any | null;
  list?: any | null;
  updated?: string | null;
  rebuilt?: string | null;
  total_capped?: boolean | null;
  truncated?: boolean | null;
  note?: string | null;
  described?: number | null;
  runners?: number | null;
  vocabulary?: string | null;
  available?: boolean | null;
  writeups_from?: any | null;
  hours?: number | null;
  date?: string | null;
  races_in_window?: number | null;
  with_preview?: number | null;
  with_writeup?: number | null;
  runs_requested?: number | null;
  form_lines?: number | null;
  form_cutoff?: LocalTime | null;
  early_pace?: any | null;
  even_pct?: number | null;
  fields?: any | null;
  months?: any | null;
  grades?: any | null;
  comment_scan?: any | null;
  [key: string]: any;
}

export interface TrackRef {
  track_id?: number | null;
  name?: string | null;
  region?: string | null;
  timezone?: string | null;
  latitude?: number | null;
  longitude?: number | null;
}

export interface LocalTime {
  utc?: string | null;
  local?: string | null;
}

export interface Off {
  utc?: string | null;
  delay_s?: number | null;
}

export interface Freshness {
  first_seen?: string | null;
  results_received?: string | null;
  results_delay_s?: number | null;
  updated?: string | null;
}

export interface BeforeRace {
  rain_6h_mm?: number | null;
  rain_24h_mm?: number | null;
  wind_avg_6h_kph?: number | null;
}

export interface Weather {
  hour_utc?: string | null;
  temp_c?: number | null;
  humidity_pct?: number | null;
  wind_kph?: number | null;
  gust_kph?: number | null;
  wind_from?: string | null;
  wind_deg?: number | null;
  precip_mm?: number | null;
  conditions?: string | null;
  before_race?: BeforeRace | null;
  source?: string | null;
}

export interface TrainerRef {
  trainer_id?: number | null;
  name?: string | null;
}

export interface OwnerRef {
  owner_id?: number | null;
  name?: string | null;
}

export interface LastRace {
  race_id?: number | null;
  start?: string | null;
  kg?: number | null;
  age_months?: number | null;
  days_before?: number | null;
}

export interface Weight {
  kg?: number | null;
  status?: string | null;
  last_race?: LastRace | null;
  change_kg?: number | null;
}

export interface StartingPrice {
  fraction?: string | null;
  decimal?: number | null;
}

export interface Margin {
  raw?: string | null;
  lengths?: number | null;
}

export interface Runner {
  trap?: number | null;
  rug?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  sex?: string | null;
  colour?: string | null;
  born?: string | null;
  age_months?: number | null;
  sire?: string | null;
  dam?: string | null;
  trainer?: TrainerRef | null;
  owner?: OwnerRef | null;
  weight_kg?: number | null;
  weight?: Weight | null;
  handicap_metres?: number | null;
  sp?: StartingPrice | null;
  position?: number | null;
  runner_status?: string | null;
  btn?: Margin | null;
}

export interface Betfair {
  selection_id?: number | null;
  back_price?: number | null;
  lay_price?: number | null;
  last_update?: string | null;
}

export interface ResultRunner {
  position?: number | null;
  trap?: number | null;
  rug?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  trainer?: TrainerRef | null;
  sp?: StartingPrice | null;
  btn?: Margin | null;
  sectional_s?: number | null;
  sectional_position?: number | null;
  run_time_s?: number | null;
  avg_speed_kmh?: number | null;
  avg_speed_mph?: number | null;
  adjusted_time_s?: number | null;
  weight_kg?: number | null;
  weight?: Weight | null;
  betfair?: Betfair | null;
  price_at?: PriceAt | null;
}

export interface Received {
  utc?: string | null;
  delay_s?: number | null;
}

export interface RaceResult {
  result_status?: string | null;
  positions?: Array<ResultRunner> | null;
  forecast_dividend?: string | null;
  tricast_dividend?: string | null;
  prize_money?: string | null;
  off?: Off | null;
  received?: Received | null;
  weather?: Weather | null;
  weather_absent?: string | null;
  all_runners?: Array<DeclaredRunner> | null;
}

export interface Race {
  race_id?: number | null;
  meeting_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  race_number?: number | null;
  grade?: string | null;
  class_letter?: string | null;
  class_number?: number | null;
  distance_m?: number | null;
  race_type?: string | null;
  is_handicap?: boolean | null;
  going?: string | null;
  field_size?: number | null;
  scheduled_start?: LocalTime | null;
  start_time_known?: boolean | null;
  status?: string | null;
  off?: Off | null;
  freshness?: Freshness | null;
  weather?: Weather | null;
  runners?: Array<Runner> | null;
  result?: RaceResult | null;
  weather_absent?: string | null;
}

export interface RaceWeather {
  race_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  matched_on?: string | null;
  weather?: Weather | null;
  weather_absent?: string | null;
}

export interface InRunning {
  summary?: string | null;
  events?: Array<{ [key: string]: string | null }> | null;
}

export interface Comment {
  in_running?: InRunning | null;
}

export interface RaceCommentsRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  position?: number | null;
  comments?: Comment | null;
}

export interface RaceComments {
  race_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  race_number?: number | null;
  scheduled_start?: string | null;
  status?: string | null;
  kind?: string | null;
  runners?: Array<RaceCommentsRunner> | null;
}

export interface WriteupRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  position?: number | null;
  line?: string | null;
}

export interface Writeup {
  headline?: string | null;
  preview?: string | null;
  report?: string | null;
  runners?: Array<WriteupRunner> | null;
  written_at?: string | null;
}

export interface RaceWriteupDetail {
  race_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  race_number?: number | null;
  scheduled_start?: string | null;
  status?: string | null;
  writeup?: Writeup | null;
}

export interface RaceWriteupRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  position?: number | null;
  line?: string | null;
}

export interface RaceWriteup {
  race_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  race_number?: number | null;
  scheduled_start?: string | null;
  status?: string | null;
  preview?: string | null;
  written_at?: string | null;
  headline?: string | null;
  report?: string | null;
  runners?: Array<RaceWriteupRunner> | null;
}

export interface CommentsVocabularyInRunning {
  regions?: Array<string> | null;
  events?: { [key: string]: string | null } | null;
  places?: { [key: string]: string | null } | null;
  about?: string | null;
}

export interface PreRace {
  regions?: Array<string> | null;
  verdicts?: { [key: string]: string | null } | null;
  traits?: { [key: string]: string | null } | null;
  about?: string | null;
}

export interface CommentsVocabulary {
  in_running?: CommentsVocabularyInRunning | null;
  pre_race?: PreRace | null;
}

export interface Result {
  received?: string | null;
  delay_s?: number | null;
}

export interface RaceStatus {
  race_id?: number | null;
  status?: string | null;
  scheduled_start?: LocalTime | null;
  off?: Off | null;
  results?: Result | null;
  result_status?: string | null;
}

export interface BucketDog {
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
  avg_vs_par_s?: number | null;
  note?: string | null;
}

export interface Pace {
  avg_split_vs_par_s?: number | null;
  avg_closing_vs_par_s?: number | null;
  runs_with_sectional?: number | null;
}

export interface AllDog {
  runs?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
  avg_vs_par_s?: number | null;
  pace?: Pace | null;
}

export interface Bucket {
  days?: string | null;
  description?: string | null;
  dog?: BucketDog | null;
  all_dogs?: AllDog | null;
}

export interface Scope {
  min_runs_for_rate?: number | null;
  population_window?: string | null;
  note?: string | null;
}

export interface DogLayoff {
  dog_id?: number | null;
  name?: string | null;
  region?: string | null;
  buckets?: Array<Bucket> | null;
  scope?: Scope | null;
  note?: string | null;
}

export interface Filter {
  track_id?: number | null;
  distance_m?: number | null;
  window?: number | null;
}

export interface Run {
  date?: string | null;
  track?: string | null;
  distance_m?: number | null;
  grade?: string | null;
  trap?: number | null;
  position?: number | null;
  time_s?: number | null;
  par_s?: number | null;
  vs_par_s?: number | null;
  sectional_s?: number | null;
}

export interface Trend {
  runs?: number | null;
  runs_with_par?: number | null;
  window?: string | null;
  vs_par_change_s?: number | null;
  run_to_run_stdev_s?: number | null;
  note?: string | null;
}

export interface DogTrend {
  dog_id?: number | null;
  name?: string | null;
  filter?: Filter | null;
  runs?: Array<Run> | null;
  trend?: Trend | null;
  note?: string | null;
}

export interface Matching {
  axes?: Array<string> | null;
  relaxed?: Array<any> | null;
  window?: string | null;
  found?: number | null;
  returned?: number | null;
  note?: string | null;
}

export interface DiffersOn {
  field?: string | null;
  this?: string | number | null;
  that?: string | number | null;
}

export interface PrecedentResult {
  winner_trap?: number | null;
  winning_time_s?: number | null;
  vs_par_s?: number | null;
  winner_sp_decimal?: number | null;
}

export interface Precedent {
  race_id?: number | null;
  date?: string | null;
  grade?: string | null;
  field_size?: number | null;
  matched_on?: Array<string> | null;
  differs_on?: Array<DiffersOn> | null;
  result?: PrecedentResult | null;
}

export interface RacePrecedents {
  race_id?: number | null;
  track?: TrackRef | null;
  distance_m?: number | null;
  grade?: string | null;
  field_size?: number | null;
  going?: number | null;
  matching?: Matching | null;
  precedents?: Array<Precedent> | null;
  note?: string | null;
}

export interface Field {
  runners?: number | null;
  avg_first_split_s?: number | null;
  with_split_figure?: number | null;
}

export interface RaceFieldRunnerPace {
  avg_first_split_s?: number | null;
  runs?: number | null;
}

export interface Here {
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  scope?: string | null;
}

export interface FromThisTrap {
  track_trap_win_pct?: number | null;
  track_trap_runs?: number | null;
}

export interface AtThisGrade {
  grade?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
}

export interface Layoff {
  days_since_last_run?: number | null;
  band?: string | null;
  band_runs?: number | null;
  band_wins?: number | null;
  band_win_pct?: number | null;
}

export interface RaceFieldRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  pace?: RaceFieldRunnerPace | null;
  here?: Here | null;
  from_this_trap?: FromThisTrap | null;
  at_this_grade?: AtThisGrade | null;
  layoff?: Layoff | null;
}

export interface Thin {
  trap?: number | null;
  dog_name?: string | null;
  reason?: string | null;
  min_runs?: number | null;
}

export interface RaceField {
  race_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  distance_m?: number | null;
  grade?: string | null;
  is_handicap?: boolean | null;
  scheduled_start?: LocalTime | null;
  field?: Field | null;
  runners?: Array<RaceFieldRunner> | null;
  thin?: Array<Thin> | null;
  form_state_computed_utc?: string | null;
  note?: string | null;
}

export interface Trap {
  trap?: number | null;
  wins?: number | null;
  win_pct?: number | null;
}

export interface TrapBias {
  sample_races?: number | null;
  even_break_pct?: number | null;
  traps?: Array<Trap> | null;
  note?: string | null;
}

export interface WinningTime {
  sample_races?: number | null;
  window?: string | null;
  average_s?: number | null;
  fastest_s?: number | null;
  stdev_s?: number | null;
}

export interface ConditionField {
  runners?: number | null;
  avg_career_win_pct?: number | null;
  avg_career_runs?: number | null;
  least_experienced?: number | null;
  most_experienced?: number | null;
}

export interface Condition {
  trap_bias?: TrapBias | null;
  winning_time?: WinningTime | null;
  field?: ConditionField | null;
}

export interface QuickestAway {
  trap?: number | null;
  dog_name?: string | null;
}

export interface SlowestAway {
  trap?: number | null;
  dog_name?: string | null;
}

export interface WithoutData {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  runs?: number | null;
  reason?: string | null;
}

export interface RaceAnalysisPaceScope {
  window?: string | null;
  same_track?: boolean | null;
  same_distance?: boolean | null;
  handicaps?: string | null;
  min_runs?: number | null;
  note?: string | null;
}

export interface RaceAnalysisPace {
  field_avg_first_split_s?: number | null;
  spread_s?: number | null;
  quickest_away?: QuickestAway | null;
  slowest_away?: SlowestAway | null;
  with_data?: number | null;
  without_data?: Array<WithoutData> | null;
  scope?: RaceAnalysisPaceScope | null;
}

export interface RaceAnalysisRunnerPace {
  avg_first_split_s?: number | null;
  best_s?: number | null;
  vs_field_s?: number | null;
  runs?: number | null;
}

export interface RaceAnalysisRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  pace?: RaceAnalysisRunnerPace | null;
}

export interface RaceAnalysis {
  race_id?: number | null;
  track?: TrackRef | null;
  distance_m?: number | null;
  grade?: string | null;
  going?: string | null;
  is_handicap?: boolean | null;
  conditions?: Condition | null;
  pace?: RaceAnalysisPace | null;
  runners?: Array<RaceAnalysisRunner> | null;
  note?: string | null;
}

export interface EarlyPace {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  avg_first_split_s?: number | null;
  best_s?: number | null;
  runs?: number | null;
  vs_field_s?: number | null;
}

export interface RacePaceField {
  avg_first_split_s?: number | null;
  spread_s?: number | null;
  with_data?: number | null;
  without_data?: Array<WithoutData> | null;
}

export interface RacePaceScope {
  window?: string | null;
  same_track?: boolean | null;
  same_distance?: boolean | null;
  handicaps?: string | null;
  min_runs?: number | null;
  note?: string | null;
}

export interface MapRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  split_rank?: number | null;
  lengths_off_quickest?: number | null;
  band?: string | null;
  avg_first_split_s?: number | null;
  runs?: number | null;
  reason?: string | null;
}

export interface Map {
  runners?: Array<MapRunner> | null;
  seconds_per_length?: number | null;
  bands?: string | null;
  note?: string | null;
}

export interface RacePace {
  race_id?: number | null;
  track?: TrackRef | null;
  distance_m?: number | null;
  grade?: string | null;
  is_handicap?: boolean | null;
  early_pace?: Array<EarlyPace> | null;
  field?: RacePaceField | null;
  scope?: RacePaceScope | null;
  map?: Map | null;
  note?: string | null;
}

export interface RaceConditionsField {
  runners?: number | null;
  avg_career_win_pct?: number | null;
  avg_career_runs?: number | null;
  least_experienced?: number | null;
  most_experienced?: number | null;
}

export interface RaceConditions {
  race_id?: number | null;
  track?: TrackRef | null;
  distance_m?: number | null;
  grade?: string | null;
  going?: string | null;
  trap_bias?: TrapBias | null;
  winning_time?: WinningTime | null;
  field?: RaceConditionsField | null;
  note?: string | null;
}

export interface Form {
  race_id?: number | null;
  date_local?: string | null;
  track?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  trap?: number | null;
  position?: number | null;
  runner_status?: string | null;
  btn?: Margin | null;
  sp?: StartingPrice | null;
  sectional_s?: number | null;
  run_time_s?: number | null;
  weight_kg?: number | null;
  sectional_position?: number | null;
}

export interface RaceFormRunner {
  trap?: number | null;
  rug?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  sex?: string | null;
  colour?: string | null;
  born?: string | null;
  age_months?: number | null;
  sire?: string | null;
  dam?: string | null;
  trainer?: TrainerRef | null;
  owner?: OwnerRef | null;
  weight_kg?: number | null;
  weight?: Weight | null;
  handicap_metres?: number | null;
  sp?: StartingPrice | null;
  position?: number | null;
  runner_status?: string | null;
  btn?: Margin | null;
  form?: Array<Form> | null;
}

export interface RaceForm {
  race_id?: number | null;
  meeting_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  race_number?: number | null;
  grade?: string | null;
  class_letter?: string | null;
  class_number?: number | null;
  distance_m?: number | null;
  race_type?: string | null;
  is_handicap?: boolean | null;
  going?: string | null;
  field_size?: number | null;
  scheduled_start?: LocalTime | null;
  start_time_known?: boolean | null;
  status?: string | null;
  off?: Off | null;
  freshness?: Freshness | null;
  runners?: Array<RaceFormRunner> | null;
  result?: RaceResult | null;
}

export interface RaceMarketRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  sp?: StartingPrice | null;
  betfair?: Betfair | null;
}

export interface RaceMarket {
  race_id?: number | null;
  betfair_market_id?: string | null;
  total_market_value?: number | null;
  runners?: Array<RaceMarketRunner> | null;
}

export interface BreakdownRow {
  group?: string | null;
  label?: string | null;
  races?: number | null;
  share_pct?: number | null;
  ran?: number | null;
  won?: number | null;
  win_pct?: number | null;
  even_pct?: number | null;
  stakes?: number | null;
  returned?: number | null;
  return_per_1?: number | null;
  hits?: number | null;
  hit_pct?: number | null;
  led_early?: number | null;
  led_early_pct?: number | null;
  led_early_won_pct?: number | null;
  even_when_ran_pct?: number | null;
  roi_pct?: number | null;
  won_when_ran_pct?: number | null;
}

export interface MeetingRace {
  race_id?: number | null;
  race_number?: number | null;
  grade?: string | null;
  distance_m?: number | null;
  scheduled_start?: LocalTime | null;
  start_time_known?: boolean | null;
  status?: string | null;
  field_size?: number | null;
}

export interface Meeting {
  meeting_id?: number | null;
  track?: TrackRef | null;
  date_local?: string | null;
  races?: Array<MeetingRace> | null;
}

export interface CalendarDay {
  date?: string | null;
  track_id?: number | null;
  track?: string | null;
  region?: string | null;
  meetings?: number | null;
  races?: number | null;
}

export interface TrackSpeed {
  measured_vs_par_s?: number | null;
  spread_s?: number | null;
  races_measured?: number | null;
  published_going?: number | null;
  published_implies_s?: number | null;
  agreement_s?: number | null;
  note?: string | null;
}

export interface Fastest {
  race_id?: number | null;
  vs_par_s?: number | null;
}

export interface Summary {
  races?: number | null;
  races_with_times?: number | null;
  distances_m?: Array<number> | null;
  grades?: Array<string> | null;
  fastest?: Fastest | null;
}

export interface TrapWins {
  trap?: number | null;
  wins?: number | null;
}

export interface MeetingAnalysisRace {
  race_id?: number | null;
  race_number?: number | null;
  grade?: string | null;
  distance_m?: number | null;
  winner_trap?: number | null;
  winning_time_s?: number | null;
  vs_par_s?: number | null;
}

export interface MeetingAnalysis {
  meeting_id?: number | null;
  track?: TrackRef | null;
  date_local?: string | null;
  track_speed?: TrackSpeed | null;
  summary?: Summary | null;
  trap_wins?: Array<TrapWins> | null;
  races?: Array<MeetingAnalysisRace> | null;
  note?: string | null;
}

export interface ByGrade {
  grade?: string | null;
  races?: number | null;
  wins?: number | null;
}

export interface Career {
  total_races?: number | null;
  total_wins?: number | null;
  win_pct?: number | null;
  by_grade?: Array<ByGrade> | null;
  first_run?: string | null;
  last_run?: string | null;
  days_since_last_run?: number | null;
}

export interface Dog {
  dog_id?: number | null;
  name?: string | null;
  born?: string | null;
  age_months?: number | null;
  sex?: string | null;
  colour?: string | null;
  season?: string | null;
  sire?: string | null;
  dam?: string | null;
  career?: Career | null;
  match_type?: string | null;
  match_score?: number | null;
}

export interface DogRun {
  race_id?: number | null;
  date_local?: string | null;
  track?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  trap?: number | null;
  position?: number | null;
  runner_status?: string | null;
  btn?: Margin | null;
  sp?: StartingPrice | null;
  sectional_s?: number | null;
  run_time_s?: number | null;
  weight_kg?: number | null;
  sectional_position?: number | null;
}

export interface DogTrial {
  trial_id?: number | null;
  date_local?: string | null;
  track?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  going?: string | null;
  dogs?: number | null;
  trap?: number | null;
  position?: number | null;
  btn?: Margin | null;
  sectional_s?: number | null;
  run_time_s?: number | null;
  adjusted_time_s?: number | null;
  weight_kg?: number | null;
}

export interface DogEntry {
  race_id?: number | null;
  track?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  trap?: number | null;
  scheduled_start?: LocalTime | null;
}

export interface DogPrice {
  race_id?: number | null;
  date_local?: string | null;
  track?: string | null;
  position?: number | null;
  sp?: StartingPrice | null;
  betfair?: Betfair | null;
}

export interface HeadToHeadDogCareer {
  total_races?: number | null;
  total_wins?: number | null;
  win_pct?: number | null;
}

export interface HeadToHeadDog {
  dog_id?: number | null;
  name?: string | null;
  career?: HeadToHeadDogCareer | null;
}

export interface HeadToHeadRace {
  race_id?: number | null;
  date_local?: string | null;
  track?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  positions?: { [key: string]: number | null } | null;
}

export interface HeadToHead {
  dogs?: Array<HeadToHeadDog> | null;
  shared_races?: number | null;
  finished_ahead?: { [key: string]: number | null } | null;
  races?: Array<HeadToHeadRace> | null;
}

export interface DogPaceDog {
  dog_id?: number | null;
  name?: string | null;
}

export interface DogPacePace {
  runs?: number | null;
  runs_full_field?: number | null;
  profile?: string | null;
  reliability?: number | null;
  avg_bend_rank?: number | null;
  avg_finish?: number | null;
  position_gain?: number | null;
  gain_consistency?: number | null;
  led_at_bend?: number | null;
  top_2_at_bend?: number | null;
  win_rate?: number | null;
}

export interface ByTrip {
  track?: TrackRef | null;
  distance_m?: number | null;
  runs?: number | null;
  runs_full_field?: number | null;
  profile?: string | null;
  reliability?: number | null;
  avg_bend_rank?: number | null;
  avg_finish?: number | null;
  position_gain?: number | null;
  gain_consistency?: number | null;
  led_at_bend?: number | null;
  top_2_at_bend?: number | null;
  win_rate?: number | null;
}

export interface MinimumRun {
  overall?: number | null;
  per_trip?: number | null;
}

export interface Method {
  measured_from?: string | null;
  minimum_runs?: MinimumRun | null;
  note?: string | null;
  position_gain?: string | null;
  thresholds?: { [key: string]: string | null } | null;
}

export interface DogPace {
  dog?: DogPaceDog | null;
  pace?: DogPacePace | null;
  by_trip?: Array<ByTrip> | null;
  method?: Method | null;
}

export interface Overall {
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
  first_run?: string | null;
  last_run?: string | null;
}

export interface ByDistance {
  distance_m?: number | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
  best_time_s?: number | null;
  avg_time_s?: number | null;
}

export interface ByTrap {
  trap?: number | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
}

export interface ByTrack {
  track?: string | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
}

export interface DogStatsByGrade {
  grade?: string | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
}

export interface ByGoing {
  going?: string | null;
  going_values?: Array<number> | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
}

export interface ByTrainer {
  trainer?: TrainerRef | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
  avg_vs_par_s?: number | null;
  first_run?: string | null;
  last_run?: string | null;
  note?: string | null;
}

export interface DogStatsFilter {
  track_id?: number | null;
  distance_m?: number | null;
  grade?: string | null;
  trap?: number | null;
  last_n?: number | null;
  date_from?: string | null;
  date_to?: string | null;
  group_by?: string | null;
}

export interface Missing {
  starts?: number | null;
  no_position?: number | null;
  no_trap?: number | null;
  no_going?: number | null;
  no_grade?: number | null;
  no_distance?: number | null;
  note?: string | null;
}

export interface DogStats {
  dog_id?: number | null;
  name?: string | null;
  overall?: Overall | null;
  by_distance?: Array<ByDistance> | null;
  by_trap?: Array<ByTrap> | null;
  by_track?: Array<ByTrack> | null;
  by_grade?: Array<DogStatsByGrade> | null;
  by_going?: Array<ByGoing> | null;
  by_trainer?: Array<ByTrainer> | null;
  filter?: DogStatsFilter | null;
  note?: string | null;
  calculated_at?: string | null;
  calculated_from?: string | null;
  missing?: Missing | null;
  by_period?: Array<StatsPeriod> | null;
  by_light?: unknown | null;
  by_rain?: unknown | null;
  by_comment?: unknown | null;
}

export interface TrainerFiguresByTrack {
  track?: string | null;
  runners?: number | null;
  wins?: number | null;
}

export interface TrainerFigures {
  runners_12m?: number | null;
  wins_12m?: number | null;
  win_pct_12m?: number | null;
  by_track?: Array<TrainerFiguresByTrack> | null;
}

export interface Trainer {
  trainer_id?: number | null;
  name?: string | null;
  slug?: string | null;
  regions?: Array<string> | null;
  stats?: TrainerFigures | null;
  match_type?: string | null;
  match_score?: number | null;
}

export interface TrainerEntry {
  race_id?: number | null;
  track?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  scheduled_start?: LocalTime | null;
}

export interface TrainerRun {
  dog_id?: number | null;
  dog_name?: string | null;
  race_id?: number | null;
  date_local?: string | null;
  track?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  trap?: number | null;
  position?: number | null;
  runner_status?: string | null;
  btn?: Margin | null;
  sp?: StartingPrice | null;
  sectional_s?: number | null;
  run_time_s?: number | null;
  weight_kg?: number | null;
  sectional_position?: number | null;
}

export interface TrainerStatsByGrade {
  grade?: string | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
}

export interface TrainerStats {
  trainer_id?: number | null;
  name?: string | null;
  window_months?: number | null;
  track_id?: number | null;
  overall?: Overall | null;
  by_track?: Array<ByTrack> | null;
  by_distance?: Array<ByDistance> | null;
  by_going?: Array<ByGoing> | null;
  by_trap?: Array<ByTrap> | null;
  by_grade?: Array<TrainerStatsByGrade> | null;
  calculated_at?: string | null;
  calculated_from?: string | null;
  missing?: Missing | null;
  by_period?: Array<StatsPeriod> | null;
  filter?: DogStatsFilter | null;
}

export interface OwnerDog {
  dog_id?: number | null;
  name?: string | null;
}

export interface Owner {
  owner_id?: number | null;
  name?: string | null;
  slug?: string | null;
  dogs?: Array<OwnerDog> | null;
}

export interface OwnerStatsByTrainer {
  trainer?: string | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
}

export interface OwnerStatsByGrade {
  grade?: string | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_pct?: number | null;
  place_pct?: number | null;
}

export interface OwnerStats {
  owner_id?: number | null;
  name?: string | null;
  window_months?: number | null;
  track_id?: number | null;
  overall?: Overall | null;
  by_trainer?: Array<OwnerStatsByTrainer> | null;
  by_track?: Array<ByTrack> | null;
  by_distance?: Array<ByDistance> | null;
  by_going?: Array<ByGoing> | null;
  by_trap?: Array<ByTrap> | null;
  by_grade?: Array<OwnerStatsByGrade> | null;
  calculated_at?: string | null;
  calculated_from?: string | null;
  missing?: Missing | null;
}

export interface Coordinates {
  latitude?: number | null;
  longitude?: number | null;
  of?: string | null;
}

export interface Track {
  track_id?: number | null;
  name?: string | null;
  slug?: string | null;
  region?: string | null;
  timezone?: string | null;
  active?: boolean | null;
  distances?: Array<number> | null;
  coordinates?: Coordinates | null;
  grades?: Array<string> | null;
}

export interface TrapStat {
  distance_m?: number | null;
  races?: number | null;
  traps?: Array<Trap> | null;
}

export interface Record {
  distance_m?: number | null;
  time_s?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  date_local?: string | null;
}

export interface TrackStats {
  track_id?: number | null;
  name?: string | null;
  trap_stats?: Array<TrapStat> | null;
  records?: Array<Record> | null;
}

export interface Parent {
  sire_id?: number | null;
  name?: string | null;
  offspring?: number | null;
  active_offspring?: number | null;
  first_run?: string | null;
  last_run?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  place_pct?: number | null;
  priced_runs?: number | null;
  priced_wins?: number | null;
  expected_wins?: number | null;
  actual_vs_expected?: number | null;
  timed_runs?: number | null;
  early_pace_pct?: number | null;
  debut_runs?: number | null;
  debut_wins?: number | null;
  debut_win_pct?: number | null;
  dam_id?: number | null;
}

export interface ParentStatsOverall {
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  place_pct?: number | null;
  priced_runs?: number | null;
  priced_wins?: number | null;
  expected_wins?: number | null;
  actual_vs_expected?: number | null;
  timed_runs?: number | null;
  early_pace_pct?: number | null;
  debut_runs?: number | null;
  debut_wins?: number | null;
  debut_win_pct?: number | null;
}

export interface ByRegion {
  region?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  place_pct?: number | null;
  priced_runs?: number | null;
  priced_wins?: number | null;
  expected_wins?: number | null;
  actual_vs_expected?: number | null;
  timed_runs?: number | null;
  early_pace_pct?: number | null;
  debut_runs?: number | null;
  debut_wins?: number | null;
  debut_win_pct?: number | null;
}

export interface ParentStatsByDistance {
  band?: string | null;
  metres?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  place_pct?: number | null;
  priced_runs?: number | null;
  priced_wins?: number | null;
  expected_wins?: number | null;
  actual_vs_expected?: number | null;
  timed_runs?: number | null;
  early_pace_pct?: number | null;
  debut_runs?: number | null;
  debut_wins?: number | null;
  debut_win_pct?: number | null;
}

export interface ParentStatsByTrap {
  traps?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  place_pct?: number | null;
  priced_runs?: number | null;
  priced_wins?: number | null;
  expected_wins?: number | null;
  actual_vs_expected?: number | null;
  timed_runs?: number | null;
  early_pace_pct?: number | null;
  debut_runs?: number | null;
  debut_wins?: number | null;
  debut_win_pct?: number | null;
}

export interface ByAge {
  age?: string | null;
  label?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  place_pct?: number | null;
  priced_runs?: number | null;
  priced_wins?: number | null;
  expected_wins?: number | null;
  actual_vs_expected?: number | null;
  timed_runs?: number | null;
  early_pace_pct?: number | null;
  debut_runs?: number | null;
  debut_wins?: number | null;
  debut_win_pct?: number | null;
}

export interface ParentStatsByTrack {
  track?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  place_pct?: number | null;
  priced_runs?: number | null;
  priced_wins?: number | null;
  expected_wins?: number | null;
  actual_vs_expected?: number | null;
  timed_runs?: number | null;
  early_pace_pct?: number | null;
  debut_runs?: number | null;
  debut_wins?: number | null;
  debut_win_pct?: number | null;
}

export interface TopOffspring {
  dog_id?: number | null;
  name?: string | null;
  runs?: number | null;
  wins?: number | null;
  win_pct?: number | null;
  places?: number | null;
  first_run?: string | null;
  last_run?: string | null;
}

export interface ParentStatsMissing {
  offspring_held?: number | null;
  offspring_unraced?: number | null;
  note?: string | null;
}

export interface ParentStats {
  sire_id?: number | null;
  name?: string | null;
  kind?: string | null;
  offspring?: number | null;
  active_offspring?: number | null;
  first_run?: string | null;
  last_run?: string | null;
  overall?: ParentStatsOverall | null;
  by_region?: Array<ByRegion> | null;
  by_distance?: Array<ParentStatsByDistance> | null;
  by_trap?: Array<ParentStatsByTrap> | null;
  by_age?: Array<ByAge> | null;
  by_track?: Array<ParentStatsByTrack> | null;
  top_offspring?: Array<TopOffspring> | null;
  calculated_at?: string | null;
  calculated_from?: string | null;
  missing?: ParentStatsMissing | null;
  dam_id?: number | null;
}

export interface ProgenyCareer {
  total_races?: number | null;
  total_wins?: number | null;
  win_pct?: number | null;
}

export interface Progeny {
  dog_id?: number | null;
  name?: string | null;
  dam?: string | null;
  career?: ProgenyCareer | null;
  sire?: string | null;
}

export interface Delay24h {
  median_s?: number | null;
  p95_s?: number | null;
}

export interface Region {
  region?: string | null;
  last_sync?: string | null;
  races_awaiting_results?: number | null;
  delay_24h?: Delay24h | null;
}

export interface Status {
  regions?: Array<Region> | null;
}

export interface NotCarried {
  venues?: number | null;
  listed?: number | null;
}

export interface CoverageRegion {
  region?: string | null;
  checked?: boolean | null;
  tracks?: number | null;
  carded?: number | null;
  run?: number | null;
  resulted?: number | null;
  abandoned?: number | null;
  pending?: number | null;
  listed?: number | null;
  missing?: number | null;
  unlisted?: number | null;
  before_list?: number | null;
  not_carried?: NotCarried | null;
}

export interface CoverageTrack {
  track_id?: number | null;
  name?: string | null;
  region?: string | null;
  carried?: boolean | null;
  carded?: number | null;
  run?: number | null;
  resulted?: number | null;
  abandoned?: number | null;
  pending?: number | null;
  checked?: boolean | null;
  listed?: number | null;
  missing?: number | null;
  unlisted?: number | null;
  before_list?: number | null;
}

export interface Coverage {
  date?: string | null;
  regions?: Array<CoverageRegion> | null;
  tracks?: Array<CoverageTrack> | null;
}

export interface Minute {
  used?: number | null;
  limit?: number | null;
  resets?: string | null;
}

export interface Today {
  used?: number | null;
}

export interface Month {
  used?: number | null;
  limit?: number | null;
  resets?: string | null;
}

export interface Usage {
  key_prefix?: string | null;
  plan?: string | null;
  minute?: Minute | null;
  today?: Today | null;
  month?: Month | null;
}

export interface ComputedUtc {
  utc?: string | null;
  local?: string | null;
}

export interface Entitie {
  name?: string | null;
  count?: number | null;
  serves?: string | null;
  note?: string | null;
}

export interface TotalCoverage {
  with_sp?: number | null;
  with_betfair?: number | null;
  with_sectionals?: number | null;
}

export interface Total {
  races?: number | null;
  runners?: number | null;
  first_race?: string | null;
  last_race?: string | null;
  coverage?: TotalCoverage | null;
}

export interface ArchiveTrackCoverage {
  with_sp?: number | null;
  with_betfair?: number | null;
  with_sectionals?: number | null;
}

export interface Distance {
  distance_m?: number | null;
  races?: number | null;
  with_betfair?: number | null;
}

export interface ArchiveTrack {
  track_id?: number | null;
  name?: string | null;
  region?: string | null;
  races?: number | null;
  runners?: number | null;
  first_race?: string | null;
  last_race?: string | null;
  coverage?: ArchiveTrackCoverage | null;
  distances?: Array<Distance> | null;
}

export interface Archive {
  computed_utc?: ComputedUtc | null;
  entities?: Array<Entitie> | null;
  totals?: Total | null;
  tracks?: Array<ArchiveTrack> | null;
  fields?: Array<ArchiveField> | null;
  race_counts?: unknown | null;
}

export interface ReferenceRegion {
  code?: string | null;
  name?: string | null;
}

export interface Reference {
  regions?: Array<ReferenceRegion> | null;
  race_statuses?: Array<string> | null;
  runner_statuses?: Array<string> | null;
}

// ---- filters ----

export interface DogName {
  dog_id?: number | null;
  dog_name?: string | null;
}

export interface ChangedPosition {
  position?: number | null;
  trap?: number | null;
  dog_id?: number | null;
  run_time_s?: number | null;
  sectional_s?: number | null;
}

export interface RaceChange {
  at?: string | null;
  type?: string | null;
  trap?: number | null;
  previous_trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  replaced_by?: DogName | null;
  replaces?: DogName | null;
  result_status?: string | null;
  previous_result_status?: string | null;
  changed_fields?: Array<string> | null;
  positions?: Array<ChangedPosition> | null;
}

export interface NextTimeOut {
  finished?: number | null;
  run_again?: number | null;
  not_yet_run?: number | null;
  won?: number | null;
  win_pct?: number | null;
  usual_won?: number | null;
  usual_win_pct?: number | null;
}

export interface NextRunsComparedWith {
  region?: string | null;
  grade?: string | null;
  distance_from_m?: number | null;
  distance_to_m?: number | null;
  from_month?: string | null;
  to_month?: string | null;
  next_runs?: number | null;
  widened?: unknown | null;
}

export interface NextRun {
  race_id?: number | null;
  date_local?: string | null;
  region?: string | null;
  track?: unknown | null;
  grade?: string | null;
  distance_m?: number | null;
  runners?: number | null;
  position?: number | null;
  runner_status?: string | null;
}

export interface NextRunsRunner {
  position?: number | null;
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  run_again?: number | null;
  next_runs?: Array<NextRun> | null;
}

export interface RaceNextRuns {
  race_id?: number | null;
  region?: string | null;
  track?: TrackRef | null;
  date_local?: string | null;
  grade?: string | null;
  distance_m?: number | null;
  so_far?: unknown | null;
  verdict?: string | null;
  next_time_out?: NextTimeOut | null;
  compared_with?: NextRunsComparedWith | null;
  runners?: Array<NextRunsRunner> | null;
}

export interface PriceReading {
  read_at?: string | null;
  seconds_before_off?: number | null;
  back_price?: number | null;
  lay_price?: number | null;
}

export interface MarketHistoryRunner {
  dog_id?: number | null;
  dog_name?: string | null;
  trap?: number | null;
  prices?: Array<PriceReading> | null;
}

export interface RaceMarketHistory {
  race_id?: number | null;
  scheduled_start?: LocalTime | null;
  off?: Off | null;
  runners?: Array<MarketHistoryRunner> | null;
}

export interface CurrentMarketRunner {
  trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  back_price?: number | null;
  lay_price?: number | null;
  last_update?: string | null;
}

export interface CurrentMarket {
  race_id?: number | null;
  track?: TrackRef | null;
  race_number?: number | null;
  scheduled_start?: LocalTime | null;
  status?: string | null;
  runners?: Array<CurrentMarketRunner> | null;
}

export interface TrapHistoryPeriod {
  from?: string | null;
  to?: string | null;
  races?: number | null;
}

export interface TrapHistoryFigures {
  ran?: number | null;
  won?: number | null;
  expected?: number | null;
  won_when_ran_pct?: number | null;
  even_when_ran_pct?: number | null;
}

export interface TrapHistoryTrap {
  trap?: number | null;
  verdict?: string | null;
  direction?: string | null;
  chance_pct?: number | null;
  recent?: TrapHistoryFigures | null;
  before?: TrapHistoryFigures | null;
}

export interface TrapHistoryMonthTrap {
  trap?: number | null;
  ran?: number | null;
  won?: number | null;
  expected?: number | null;
}

export interface TrapHistoryMonth {
  month?: string | null;
  races?: number | null;
  traps?: Array<TrapHistoryMonthTrap> | null;
}

export interface TrapHistory {
  track_id?: number | null;
  name?: string | null;
  region?: string | null;
  distance_m?: number | null;
  verdict?: string | null;
  answer?: string | null;
  note?: string | null;
  recent?: TrapHistoryPeriod | null;
  before?: TrapHistoryPeriod | null;
  traps?: Array<TrapHistoryTrap> | null;
  months?: Array<TrapHistoryMonth> | null;
}

export interface AnyChange {
  at?: string | null;
  type?: string | null;
  race_id?: number | null;
  track?: TrackRef | null;
  race_number?: number | null;
  scheduled_start?: string | null;
  trap?: number | null;
  previous_trap?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  replaced_by?: DogName | null;
  replaces?: DogName | null;
  result_status?: string | null;
  previous_result_status?: string | null;
  changed_fields?: Array<string> | null;
  positions?: Array<ChangedPosition> | null;
}

export interface EventRunner {
  dog_id?: number | null;
  dog_name?: string | null;
  trap?: number | null;
  runner_status?: string | null;
  trainer_id?: number | null;
}

export interface Event {
  event_id?: string | null;
  event?: string | null;
  channel?: string | null;
  race_id?: number | null;
  track?: string | null;
  status?: string | null;
  previous_status?: string | null;
  scheduled_start?: string | null;
  ts?: string | null;
  results_delay_s?: number | null;
  result_status?: string | null;
  previous_result_status?: string | null;
  changed_fields?: Array<string> | null;
  positions?: Array<ChangedPosition> | null;
  field_size?: number | null;
  new?: boolean | null;
  runners?: Array<EventRunner> | null;
}

export interface Correction {
  corrected_at?: string | null;
  type?: string | null;
  race_id?: number | null;
  race_date?: string | null;
  region?: string | null;
  track_id?: number | null;
  dog_id?: number | null;
  old_dog_id?: number | null;
  new_dog_id?: number | null;
  kept_race_id?: number | null;
  changed_fields?: Array<string> | null;
  reason?: string | null;
}

export interface LeaderboardRow {
  rank?: number | null;
  trainer_id?: number | null;
  owner_id?: number | null;
  dog_id?: number | null;
  name?: string | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_rate?: number | null;
}

export interface DogMatch {
  dog_id?: number | null;
  name?: string | null;
  born?: string | null;
  sex?: string | null;
  sire?: string | null;
  dam?: string | null;
  regions?: Array<string> | null;
  first_run?: string | null;
  last_run?: string | null;
  matched_on?: Array<string> | null;
  confirmed?: boolean | null;
}

export interface DogIdentity {
  dog_id?: number | null;
  name?: string | null;
  born?: string | null;
  sex?: string | null;
  sire?: string | null;
  dam?: string | null;
  regions?: Array<string> | null;
  first_run?: string | null;
  last_run?: string | null;
  joined_dog_ids?: Array<number> | null;
  possible_matches?: Array<DogMatch> | null;
}

export interface StandardTime {
  distance_m?: number | null;
  grade?: string | null;
  race_type?: string | null;
  races?: number | null;
  races_with_time?: number | null;
  median_winning_time_s?: number | null;
  lower_quartile_s?: number | null;
  upper_quartile_s?: number | null;
  median_sectional_s?: number | null;
  sectional_lower_quartile_s?: number | null;
  sectional_upper_quartile_s?: number | null;
  runners?: number | null;
  runners_with_sectional?: number | null;
  sectional_coverage_pct?: number | null;
}

export interface FastestRun {
  rank?: number | null;
  dog_id?: number | null;
  dog_name?: string | null;
  run_time_s?: number | null;
  adjusted_time_s?: number | null;
  sectional_s?: number | null;
  going?: string | null;
  grade?: string | null;
  race_id?: number | null;
  date?: string | null;
}

export interface WeatherBand {
  band?: string | null;
  change_s?: number | null;
  low_s?: number | null;
  high_s?: number | null;
  clear?: boolean | null;
  runs?: number | null;
  races?: number | null;
  meetings?: number | null;
}

export interface WeatherEffect {
  track_id?: number | null;
  name?: string | null;
  region?: string | null;
  distance_m?: number | null;
  verdict?: string | null;
  answer?: string | null;
  from?: string | null;
  to?: string | null;
  runs?: number | null;
  races?: number | null;
  meetings?: number | null;
  rain?: Array<WeatherBand> | null;
  wind?: Array<WeatherBand> | null;
  temperature?: Array<WeatherBand> | null;
  tested?: unknown | null;
  note?: string | null;
}

export interface WhyEmpty {
  code?: string | null;
  text?: string | null;
}

export interface FieldCompleteness {
  region?: string | null;
  track_id?: number | null;
  track_name?: string | null;
  distance_m?: number | null;
  year?: number | null;
  field?: string | null;
  races?: number | null;
  placed_runners?: number | null;
  runners_with_value?: number | null;
  share_filled?: number | null;
  years?: unknown | null;
  lowest_share?: number | null;
  lowest_year?: number | null;
  why_empty?: WhyEmpty | null;
  counted_utc?: string | null;
}

export interface FAQAnswer {
  id?: string | null;
  group?: string | null;
  question?: string | null;
  answer?: string | null;
  url?: string | null;
  updated_at?: string | null;
}

export interface PriceAt {
  back_price?: number | null;
  lay_price?: number | null;
  read_at?: string | null;
  seconds_before_off?: number | null;
}

export interface DeclaredRunner {
  dog_id?: number | null;
  dog_name?: string | null;
  trap?: number | null;
  rug?: number | null;
  runner_status?: string | null;
  position?: number | null;
  btn?: Margin | null;
  run_time_s?: number | null;
  adjusted_time_s?: number | null;
  sectional_s?: number | null;
  sp?: StartingPrice | null;
  weight_kg?: number | null;
  trainer?: TrainerRef | null;
  price_at?: PriceAt | null;
}

export interface StatsPeriod {
  period?: string | null;
  runs?: number | null;
  wins?: number | null;
  places?: number | null;
  win_rate?: number | null;
  first_run?: string | null;
  last_run?: string | null;
}

export interface ArchiveField {
  region?: string | null;
  field?: string | null;
  first_date?: string | null;
  mostly_from?: number | null;
}

export interface RacecardsTodayParams {
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Filter by composed grade, e.g. A2, S1, D3, OR. */
  grade?: string | null;
  /** Filter by race distance in metres. */
  distance_m?: number | null;
  /** Race name, scheduled time, grade, distance, track and field size, and nothing else. No runners, no finishing positions, no freshness block. Defaults to false, which returns the full card. A day of GB, AU and IE racing is well over a thousand runners and their results; a summary row is about a fifth of the size, which is what you want when you are listing what is on rather than reading a field. */
  summary?: boolean | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
}

export interface RacecardsUpcomingParams {
  /** Window size in hours, 1–48. Defaults to 8, or 48 when dog_id or trainer_id is sent. */
  hours?: number | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Only cards these dogs are on: one id, or up to 50. Withdrawn dogs do not count. */
  dog_id?: Ids | null;
  /** Only cards this trainer has a runner on. */
  trainer_id?: number | null;
  /** Filter by composed grade, e.g. A2, S1, D3, OR. */
  grade?: string | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
}

export interface RacesListParams {
  /** Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one call against your rate limit. If any id has no record the whole request is refused with 400 invalid_id naming it, rather than quietly returning the rest. */
  ids?: Ids | null;
  /** Start of the date range, track-local calendar date (YYYY-MM-DD). */
  date_from?: string | null;
  /** End of the date range, track-local calendar date, inclusive. */
  date_to?: string | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Filter by composed grade, e.g. A2, S1, D3, OR. */
  grade?: string | null;
  /** Filter by race distance in metres. */
  distance_m?: number | null;
  /** Restrict to handicap or non-handicap races. */
  is_handicap?: boolean | null;
  /** Lifecycle filter: scheduled, off, results_pending, complete, void, abandoned. */
  status?: string | null;
  /** Only races whose card, runners or result changed after this UTC time, oldest change first. Follow meta.next_cursor. Not with page. */
  updated_since?: string | Date | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
}

export interface RacesChangesParams {
  /** Only changes seen after this UTC time. Use at of the last change you have. */
  since?: string | Date | null;
}

export interface RacesNextRunsParams {
  /** Count only runs that went off before this UTC time, in the runs and in the comparison. Must be later than the race. Defaults to now. */
  as_of?: string | Date | null;
}

export interface RacesMarketHistoryParams {
  /** Only the last price at or before this many seconds before the off, 0 to 3600. Not with from, to or cursor. */
  seconds_before_off?: number | null;
  /** Only this dog. */
  dog_id?: number | null;
  /** Readings at or after this UTC time. */
  from?: string | Date | null;
  /** Readings at or before this UTC time. */
  to?: string | Date | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Readings per page, 1 to 50. Every runner is read at the same moment, so 50 means up to 50 prices per dog. */
  limit?: number | null;
}

export interface RacesMarketsParams {
  /** Races that start within this many minutes, 1 to 60. Defaults to 5 when no ids are sent. */
  minutes_to_off?: number | null;
  /** Races to read, up to 50 ids, dash or comma separated. Each id costs one call against your rate limit. If any id has no record the whole request is refused with 400 invalid_id. */
  ids?: Ids | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Only races with a newer price than this UTC time. Send meta.last_update of your last answer. The last ten seconds are read again, so a race can repeat. */
  changed_since?: string | Date | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface TracksTrapHistoryParams {
  /** Race distance in metres. A distance not raced at the track is a 404, which lists those that are. */
  distance_m: number;
}

export interface ChangesListParams {
  /** Only changes after this UTC time. Leave it out for the last 24 hours. To go on from your last call, send the meta.complete_to it gave. */
  since?: string | Date | null;
  /** Only these kinds of change, one or several, comma separated: start_time_changed, runner_withdrawn, reserve_promoted, runner_added, trap_changed, runner_reinstated, card_redrawn or result_updated. */
  type?: string | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Only changes that touch this dog: those that name it, also as the dog that was replaced or came in, and a new start time, a redrawn card or a corrected result of a race it is in. */
  dog_id?: number | null;
  /** The same for every dog of one trainer. */
  trainer_id?: number | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface ChangesEventsParams {
  /** Only events sent since this UTC time, such as the time your server went down. Leave it out for all that are kept. */
  since?: string | Date | null;
  /** Only these events, one or several, comma separated: race.status_changed, result.received, result.updated or card.updated. */
  event?: string | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Only events on this race. */
  race_id?: number | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface ChangesCorrectionsParams {
  /** Only corrections made since this UTC time. Use the time you started your last import or your last call. Leave it out for all that are kept. */
  since?: string | Date | null;
  /** Only races in this country, and dogs that have run there: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Only one kind: race_corrected, runner_corrected, price_corrected, dog_joined, dog_renamed or race_removed. */
  type?: "race_corrected" | "runner_corrected" | "price_corrected" | "dog_joined" | "dog_renamed" | "race_removed" | null;
  /** Only corrections to one field, under its name in changed_fields, such as sp, run_time_s, distance_m, trainer or dog_id. A name it does not know gets the full list back. */
  field?: string | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface ResultsLeaderboardsParams {
  /** What to rank: trainer, which is used when you leave this out, owner or dog. */
  entity?: "trainer" | "owner" | "dog" | null;
  /** What to rank by, highest first. wins when you leave this out. */
  sort?: "wins" | "runs" | "win_rate" | null;
  /** The first day to count, by the date at the track. Leave out both dates for the last 30 days. */
  date_from?: string | Date | null;
  /** The last day to count, itself included. Leave it out for up to the newest day there is. A period can be up to a year. */
  date_to?: string | Date | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Filter by race distance in metres. */
  distance_m?: number | null;
  /** Filter by composed grade, e.g. A2, S1, D3, OR. */
  grade?: string | null;
  /** List only those with at least this many runs. Without it, sort=win_rate asks for 20 runs, or 10 for a dog, so that one lucky run does not lead the table. */
  min_runs?: number | null;
  /** Pass meta.next_cursor back for the next page. The tables are built again each night. A cursor from before that carries on from the same place in the new tables, so a name can come twice or be missed: when meta.computed_utc changes between two pages, start again for an exact list. */
  cursor?: string | null;
  /** How many to list, 1–50. Defaults to 50. */
  limit?: number | null;
}

export interface TracksStandardTimesParams {
  /** One race distance in metres. Leave it out for every distance at the track. A distance not raced there answers 404 and lists the ones that are. */
  distance_m?: number | null;
  /** One grade, such as A3. Leave it out for every grade, a row for each. */
  grade?: string | null;
  /** The first day to count, by the date at the track. Leave out both dates for the last 365 days. */
  date_from?: string | Date | null;
  /** The last day to count, itself included. Both dates together cover up to 366 days. */
  date_to?: string | Date | null;
  /** Only races run on this going, in Great Britain and Ireland. Australian going is a word with no figure, so it is in none of these. See where each going band starts and ends. */
  going?: "fast" | "slightly_fast" | "standard" | "slightly_slow" | "slow" | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface TracksFastestParams {
  /** The race distance in metres. A distance not raced there answers 404 and lists the ones that are. */
  distance_m: number;
  /** The first day to count, by the date at the track. Leave out both dates for the last 30 days. */
  date_from?: string | Date | null;
  /** The last day to count, itself included. Leave it out for up to today. */
  date_to?: string | Date | null;
  /** What to rank by: run_time_s, the dog's own time to the line, which is used when you leave this out; adjusted_time_s, that time with the going allowed for; or sectional_s, the time to the first timing point. */
  measure?: "run_time_s" | "adjusted_time_s" | "sectional_s" | null;
  /** true gives each dog once, with its fastest run. Without it a dog is listed for every run that is fast enough. */
  one_per_dog?: boolean | null;
  /** Only Flat races or only Hurdles. */
  race_type?: "Flat" | "Hurdles" | null;
  /** How many to list, 1–50. Defaults to 50. */
  limit?: number | null;
}

export interface TracksWeatherEffectParams {
  /** The race distance in metres. Needed: the same weather can matter over one distance and not another. A distance not raced there answers 404 and lists the ones that are. */
  distance_m: number;
}

export interface ArchiveCompletenessParams {
  /** One field or several, comma separated: run_time_s, adjusted_time_s, sectional_s, going, weight_kg, trainer, owner, comment, weather, sp, back_price, lay_price, grade, prize_money or scheduled_start, which is a published start time. Leave it out for all of them. */
  field?: string | null;
  /** The first year, such as 2018. */
  year_from?: number | null;
  /** The last year. Defaults to the year we are in. */
  year_to?: number | null;
  /** Only rows where at least this share of placed runners has the value, from 0 to 1: 0.9 is 90%. */
  min_share?: number | null;
  /** true gives only the tracks that reach min_share on every field asked for in every year of the range, in one row for each track and field. It needs year_from and min_share. */
  every_year?: boolean | null;
  /** Only tracks in this country: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** track counts all distances at a track together, with distance_m null. distance gives each distance a row of its own. Defaults to track. */
  by?: "track" | "distance" | null;
  /** Only this distance, in metres, at each track. */
  distance_m?: number | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface FaqParams {
  /** A question in plain words. The answers that fit come first. */
  q?: string | null;
  /** One group of answers. */
  group?: string | null;
  /** The page, from 1. */
  page?: number | null;
  /** Answers on a page. */
  per_page?: number | null;
}

export interface RacesFieldParams {
  /** Count only runs before this UTC time. Defaults to the start of the race, and cannot be later than it. */
  as_of?: string | Date | null;
}

export interface WriteupsUpcomingParams {
  /** Window size in hours, 1 to 48. Defaults to 24. */
  hours?: number | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface WriteupsResultsParams {
  /** Window size in hours, 1 to 168. Defaults to 24. Not with date. */
  hours?: number | null;
  /** Every race run on this date (YYYY-MM-DD), instead of a window of hours. */
  date?: string | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface DogsTrendParams {
  /** Only runs at this track. */
  track_id?: number | null;
  /** Only runs over this distance. */
  distance_m?: number | null;
  /** How many recent runs to read, 4 to 40. Defaults to 12. */
  window?: number | null;
}

export interface RacesPrecedentsParams {
  /** How many precedents to return, 1 to 50. Defaults to 20. */
  limit?: number | null;
}

export interface RacesFormParams {
  /** Form lines per runner, most recent first. Default 6, maximum 12. */
  runs?: number | null;
}

export interface ResultsTodayParams {
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
}

export interface ResultsYesterdayParams {
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
}

export interface ResultsSearchParams {
  /** Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one call against your rate limit. If any id has no record the whole request is refused with 400 invalid_id naming it, rather than quietly returning the rest. */
  ids?: Ids | null;
  /** Start of the date range, track-local calendar date (YYYY-MM-DD). */
  date_from?: string | null;
  /** End of the date range, track-local calendar date, inclusive. */
  date_to?: string | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Filter by composed grade, e.g. A2, S1, D3, OR. */
  grade?: string | null;
  /** Filter by race distance in metres. */
  distance_m?: number | null;
  /** Restrict to one dog's races. */
  dog_id?: number | null;
  /** Restrict to one trainer's runners. */
  trainer_id?: number | null;
  /** Restrict to one owner's runners. */
  owner_id?: number | null;
  /** Only races won from this trap, 1 to 8. A dead heat counts if either winner ran from it. */
  winner_trap?: number | null;
  /** Only races whose winner started at this decimal price or longer, e.g. 4 for 3/1 and bigger. */
  winner_sp_min?: number | null;
  /** Only races whose winner started at this decimal price or shorter, e.g. 2 for evens or odds-on. */
  winner_sp_max?: number | null;
  /** The going, by band: fast (a going figure of +20 or higher), slightly_fast, standard (no allowance), slightly_slow or slow (-20 or lower). Great Britain only: no going is published for Australian or Irish races, so this filter finds none of them. */
  going?: "fast" | "slightly_fast" | "standard" | "slightly_slow" | "slow" | null;
  /** Live Plus. Only races whose winner's comment carries this event, a name from the comment vocabulary: an in-running event for Great Britain and Ireland (e.g. slow_start, crowded, led_throughout), or a pre-race verdict or trait for Australia (e.g. strong_chance, early_speed). One call reads up to 4,000 races, so a page can hold fewer than limit while older races remain: follow meta.next_cursor until it is null. meta.comment_scan says how far each call read. */
  winner_comment?: string | null;
  /** Live Plus. With an in-running winner_comment, only where it happened at this place, e.g. bend_1, run_in, back_straight. */
  comment_place?: string | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
  /** true for handicap races only, where the dogs start from different marks, or false to leave them out. We mark handicaps in British races only, so true finds none in Ireland or Australia. */
  is_handicap?: boolean | null;
  /** Send all_runners to get every declared dog with each race, not only the placed ones: result.all_runners lists the scratched, withdrawn and reserve dogs and those that did not finish as well, each with its runner_status. It works with every filter here and with cursor. limit still counts races, and a page is still one call. */
  include?: string | null;
  /** What to put the races in order of: scheduled_start, the start time, which is used when you leave this out, or winner_sp, the starting price of the winner. */
  sort?: "scheduled_start" | "winner_sp" | null;
  /** desc for the latest race or the biggest price first, which is used when you leave this out, or asc for the oldest race or the shortest price first. */
  order?: "desc" | "asc" | null;
  /** Give every dog its price at this moment before the off, 0 to 3600 seconds: 120 for two minutes out. Each then carries price_at, or null where no reading was kept. Send include=all_runners with it for every runner and not only the placed ones. */
  price_at_seconds_before_off?: number | null;
}

export interface ResultsBreakdownParams {
  /** How to group the races: trap (the winning trap), price (the winner's starting price, in six bands), going, favourite (won or beaten), month, track, distance, grade (the grade family) or runners (the field size). Four more count runners instead of races: time_of_day (morning, afternoon or evening on the track's clock), layoff (days since the dog's previous run), sex, last_run (won or beaten last time), runner_price (the runner's own starting price, in the six bands) and month_of_year (every January together, and so on); each row then gives ran, won, win_pct, the runners' fair share even_pct, and the return at starting price. */
  by: "trap" | "price" | "going" | "favourite" | "month" | "track" | "distance" | "grade" | "runners" | "time_of_day" | "layoff" | "sex" | "last_run" | "runner_price" | "month_of_year";
  /** 30 for the last 30 days, 365 for the last 12 months, all (the default) for every race on record. */
  span?: "30" | "365" | "all" | null;
  /** A custom range in place of span: the first month to count, YYYY-MM. Counts go by whole month. Not with by=track. */
  month_from?: string | null;
  /** The last month to count, YYYY-MM; this month when left out. */
  month_to?: string | null;
  /** true adds meta.months: the races in each month at this place (and grade), for drawing a date picker. */
  with_months?: boolean | null;
  /** GB, AU or IE. Needed unless a track_id is given, which sets the region itself. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Filter by race distance in metres. */
  distance_m?: number | null;
  /** Count only races run in this going band. */
  going?: "fast" | "slightly_fast" | "standard" | "slightly_slow" | "slow" | null;
  /** Count only races with this many runners, 3 to 8; 3 counts races of three or fewer. meta.fields lists the field sizes the races cover. */
  runners?: number | null;
  /** Count only races in this grade family: the letters of the race grade, so A counts A1 to A12, OR open races, HP, D and S their grades in Britain; G, M or MX in Australia. meta.grades lists the families the races cover. */
  grade?: string | null;
  /** Look for races won from this trap, 1 to 8: each row gains hits and hit_pct. */
  winner_trap?: number | null;
  /** Look for races whose winner started in this price band. */
  winner_price?: "odds_on" | "evens_to_2_1" | "9_4_to_3_1" | "7_2_to_6_1" | "13_2_to_10_1" | "over_10_1" | null;
  /** true to look for races the starting-price favourite won, false for races it lost. In a runner question, true counts only the runners that started favourite. */
  favourite?: boolean | null;
  /** Count only runners in races run at this time on the track's own clock: morning before 1pm, afternoon 1pm to 6pm, evening from 6pm. Makes it a runner question. */
  time_of_day?: "morning" | "afternoon" | "evening" | null;
  /** Count only runners this many days after their previous run. Makes it a runner question. */
  layoff?: "first_run" | "up_to_7" | "8_to_14" | "15_to_28" | "29_to_60" | "over_60" | null;
  /** Count only dogs or only bitches. Ireland records sex from 2026. Makes it a runner question. */
  sex?: "dog" | "bitch" | null;
  /** Count only runners that won, or were beaten, in their previous run (none: no run before on record). Makes it a runner question. */
  last_run?: "won" | "beaten" | "none" | null;
  /** Count only runners that started at this price, whether they won or not: with it, the return answers what £1 on every such runner brought back. Makes it a runner question. */
  runner_price?: "odds_on" | "evens_to_2_1" | "9_4_to_3_1" | "7_2_to_6_1" | "13_2_to_10_1" | "over_10_1" | null;
}

export interface ResultsLatestParams {
  /** Return results received after this UTC instant. Use freshness.results_received of the newest result you have. More than one page may have arrived since then: follow meta.next_cursor. */
  since?: string | Date | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
}

export interface MeetingsListParams {
  /** Track-local calendar date (YYYY-MM-DD). */
  date?: string | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface MeetingsTodayParams {
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface MeetingsCalendarParams {
  /** Start of the date range, track-local calendar date (YYYY-MM-DD). */
  date_from?: string | null;
  /** End of the date range, track-local calendar date, inclusive. */
  date_to?: string | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Filter to a single track. Track IDs come from List tracks. */
  track_id?: number | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface DogsSearchParams {
  /** Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one call against your rate limit. If any id has no record the whole request is refused with 400 invalid_id naming it, rather than quietly returning the rest. */
  ids?: Ids | null;
  /** Name to match. Prefix and close-match lookups both work. */
  name?: string | null;
  /** Filter by sire name. */
  sire?: string | null;
  /** Filter by dam name. */
  dam?: string | null;
  /** d (dog) or b (bitch). */
  sex?: string | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Send true to find the name when it is spelt a little differently. Apostrophes, spaces and capitals make no difference, and small spelling mistakes are forgiven. The closest names come first, each with match_type and match_score. */
  fuzzy?: boolean | null;
}

export interface DogsFormParams {
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface DogsTrialsParams {
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface DogsPricesParams {
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface DogsStatsParams {
  /** Restrict every split to this track. Combine with distance_m to ask "at this track, over this trip". */
  track_id?: number | null;
  /** Restrict every split to this distance. */
  distance_m?: number | null;
  /** Restrict every split to this grade. */
  grade?: string | null;
  /** Restrict every split to runs from this day on, by the date at the track. */
  date_from?: string | Date | null;
  /** Restrict every split to runs up to this day, itself included. */
  date_to?: string | Date | null;
  /** Get the record period by period as well, in by_period: year or month. Without dates it covers the whole career. */
  group_by?: "year" | "month" | null;
  /** Restrict every split to runs from this trap. */
  trap?: number | null;
  /** Restrict every split to its newest runs, 1 to 500, that fit the other filters: 20 for its last 20 runs. overall stays the whole career. */
  last_n?: number | null;
  /** Count the runs with any of these in-running events, each run once, in by_comment.in_running.any_of. Names come from the comment vocabulary, with a colon and a place to ask for one place. Up to 20, separated by commas. */
  events?: string | null;
}

export interface TrainersSearchParams {
  /** Trainer name or part of it. */
  name: string;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Send true to find the name when it is spelt a little differently. Apostrophes, spaces and capitals make no difference, and small spelling mistakes are forgiven. The closest names come first, each with match_type and match_score. */
  fuzzy?: boolean | null;
}

export interface TrainersRunnersParams {
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface TrainersResultsParams {
  /** Start of the date range, track-local calendar date (YYYY-MM-DD). */
  date_from?: string | null;
  /** End of the date range, track-local calendar date, inclusive. */
  date_to?: string | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface TrainersStatsParams {
  /** Rolling window in months. Default 12, maximum 60. */
  months?: number | null;
  /** Restrict every split to one track. */
  track_id?: number | null;
  /** Restrict every split to one distance. */
  distance_m?: number | null;
  /** Restrict every split to one grade. */
  grade?: string | null;
  /** The first day to count, by the date at the track. Every split goes by it. Without date_to it runs up to today. */
  date_from?: string | Date | null;
  /** The last day to count, itself included. Without date_from it goes back to the first run held. */
  date_to?: string | Date | null;
  /** Get the record period by period as well, in by_period: year or month. Without dates or months, year covers this year and the four before it, and month this month and the eleven before it. */
  group_by?: "year" | "month" | null;
}

export interface OwnersSearchParams {
  /** Owner or syndicate name, or part of it. */
  name: string;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface OwnersStatsParams {
  /** Rolling window in months. Default 12, maximum 60. */
  months?: number | null;
  /** Restrict every split to one track. */
  track_id?: number | null;
}

export interface TracksListParams {
  /** Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g. ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one call against your rate limit. If any id has no record the whole request is refused with 400 invalid_id naming it, rather than quietly returning the rest. */
  ids?: Ids | null;
  /** Filter by region code: GB, AU or IE. */
  region?: RegionCode | null;
}

export interface TracksRacesParams {
  /** Start of the date range, track-local calendar date (YYYY-MM-DD). */
  date_from?: string | null;
  /** End of the date range, track-local calendar date, inclusive. */
  date_to?: string | null;
  /** Lifecycle filter, as on Search races. */
  status?: string | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
  /** Page number (1-based), a simpler alternative to cursor. When set, the response also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page and meta.prev_page. The first page carries these even without page. Prefer cursor for long lists; use page for browsing or date-filtered queries. */
  page?: number | null;
}

export interface SiresListParams {
  /** Part of the sire's name, two characters or more. Case, spacing and a country suffix are ignored. */
  name?: string | null;
  /** What to sort by, highest first: runs (the default), offspring, active_offspring, wins, win_pct, place_pct, actual_vs_expected, early_pace_pct, debut_win_pct or last_run. name sorts A to Z. A sire whose figure could not be measured sorts last. */
  sort?: string | null;
  /** Only sires whose offspring have at least this many runs. Defaults to 100; 0 lists everyone. */
  min_runs?: number | null;
  /** true for sires with offspring that have raced in the last 90 days. */
  active?: boolean | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface SiresProgenyParams {
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface DamsListParams {
  /** Part of the dam's name, two characters or more. Case, spacing and a country suffix are ignored. */
  name?: string | null;
  /** What to sort by, highest first: runs (the default), offspring, active_offspring, wins, win_pct, place_pct, actual_vs_expected, early_pace_pct, debut_win_pct or last_run. name sorts A to Z. A dam whose figure could not be measured sorts last. */
  sort?: string | null;
  /** Only dams whose offspring have at least this many runs. Defaults to 100; 0 lists everyone. */
  min_runs?: number | null;
  /** true for dams with offspring that have raced in the last 90 days. */
  active?: boolean | null;
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface DamsProgenyParams {
  /** Opaque pagination cursor from the previous response's meta.next_cursor. */
  cursor?: string | null;
  /** Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused. */
  limit?: number | null;
}

export interface CoverageParams {
  /** The day, as a UTC date, which is the racing day in every country we carry. Defaults to today. The ledger runs from 1 December 2022 to tomorrow. */
  date?: string | null;
  /** GB, IE or AU. Omit for all three. */
  region?: RegionCode | null;
}

export interface ArchiveParams {
  /** GB, AU or IE. Omit for every region. */
  region?: RegionCode | null;
  /** false returns tracks empty, for a short answer with the field dates and the totals. Defaults to true. */
  tracks?: boolean | null;
}

export class GreyhoundAPI {
  constructor(options: GreyhoundAPIOptions);

  apiKey: string;
  baseUrl: string;
  timeout: number;
  maxRetries: number;
  maxWait: number;
  rateLimit: RateLimit;

  racecards: {
    /** Every greyhound racecard scheduled today in Great Britain and Australia, resolved per track-local calendar day, with runners, traps, grades and start times. */
    today(params?: RacecardsTodayParams): Promise<Envelope<Race[]>>;
    /** A rolling window of the next greyhound races to jump across GB, AU and IE, from the next hour up to the next 48, ordered by scheduled start time. */
    upcoming(params?: RacecardsUpcomingParams): Promise<Envelope<Race[]>>;
  };

  races: {
    /** Search the full greyhound race archive by date range, region, track, grade, distance, handicap flag and lifecycle status, with cursor pagination. */
    list(params?: RacesListParams): Promise<Envelope<Race[]>>;
    /** Full detail for one greyhound race: track, grade, distance, going, scheduled and official off-times, lifecycle status, freshness metadata and the complete runner line-up. */
    get(raceId: Id): Promise<Envelope<Race>>;
    /** Just the runners for one race: trap draws, dogs, breeding, trainers, owners, weights, and positions, times and prices once the result is in. */
    runners(raceId: Id): Promise<Envelope<Runner[]>>;
    /** Temperature, wind, gusts and rain at the track for the hour the race went off, with the rain and wind in the hours before it. */
    weather(raceId: Id): Promise<Envelope<RaceWeather>>;
    /** How each runner ran, as structured events and a one-line summary, or for Australian racing the view before the off. Live Plus plan. */
    comments(raceId: Id): Promise<Envelope<RaceComments>>;
    /** A written preview and report for one race, with a line on every runner, written from the records. Live Plus plan. */
    writeup(raceId: Id): Promise<Envelope<RaceWriteupDetail>>;
    /** The result view of a race: finishing order, starting prices, sectionals, run times, beaten distances, dividends and the exact off and receipt times. */
    result(raceId: Id): Promise<Envelope<Race>>;
    /** The lifecycle and freshness record of a race: current status, official off delay, when results arrived and how far behind the scheduled start they were. */
    status(raceId: Id): Promise<Envelope<RaceStatus>>;
    /** Races from the archive that ran under matching conditions at this track and distance, with what actually happened in them, and an explicit list of what each one matched on and where it differs. Live Plus plan. */
    precedents(raceId: Id, params?: RacesPrecedentsParams): Promise<Envelope<RacePrecedents>>;
    /** The whole field in one call: record here, grade record, layoff and the draw, per runner. Live Plus plan. */
    field(raceId: Id, params?: RacesFieldParams): Promise<Envelope<RaceField>>;
    /** Conditions and measured early pace for one race in a single request, joined per runner, the trap record at this track and distance, typical winning times, field experience, and each runner's early split with the sample behind it. Live Plus plan. */
    analysis(raceId: Id): Promise<Envelope<RaceAnalysis>>;
    /** Each runner's measured early split from past runs at this track over this exact distance, with the number of runs behind every figure and the runners we have no data for named rather than omitted. Live Plus plan. */
    pace(raceId: Id): Promise<Envelope<RacePace>>;
    /** The context one race runs in: how each trap has performed at this track over this exact distance, what a winning time looks like here, and how experienced the field is, every figure with the sample it is drawn from. Live Plus plan. */
    conditions(raceId: Id): Promise<Envelope<RaceConditions>>;
    /** The full race card with every runner's recent form attached, the race and its dogs' form lines in a single call instead of one request per runner. Live Plus plan. */
    form(raceId: Id, params?: RacesFormParams): Promise<Envelope<RaceForm>>;
    /** Factual market data for a race: each runner's starting price plus the best exchange back and lay prices captured seconds before the off, with the exchange selection id and the time they were taken. */
    market(raceId: Id): Promise<Envelope<RaceMarket>>;
    /** Every change to a race's card or its result, oldest first: withdrawals, reserves, new runners, changed traps, redrawn cards and corrected results. They stay readable after the race. */
    changes(raceId: Id, params?: RacesChangesParams): Promise<Envelope<RaceChange[]>>;
    /** How the finishers of one race have run since: the next three runs of each, how many won next time out, and how that compares with what is usual for the grade. */
    nextRuns(raceId: Id, params?: RacesNextRunsParams): Promise<Envelope<RaceNextRuns>>;
    /** Each runner's back and lay price through the last three minutes before the off, in time order, each with how many seconds before the off it was read. */
    marketHistory(raceId: Id, params?: RacesMarketHistoryParams): Promise<Envelope<RaceMarketHistory>>;
    /** The current back and lay price of every runner in the races about to start, soonest first. Withdrawn dogs are left out, and prices are null before the market opens. */
    markets(params?: RacesMarketsParams): Promise<Envelope<CurrentMarket[]>>;
  };

  writeups: {
    /** Previews for the races about to run, written from the field and its form before the off, over the next 1 to 48 hours. Live Plus plan. */
    upcoming(params?: WriteupsUpcomingParams): Promise<Envelope<RaceWriteup[]>>;
    /** Full write-ups for races already run, with the preview, the report and a line on every runner, over the last hours or for one date. Live Plus plan. */
    results(params?: WriteupsResultsParams): Promise<Envelope<RaceWriteup[]>>;
  };

  comments: {
    /** Every event, place, verdict and trait the comments endpoint can return, with its wording. Live Plus plan. */
    vocabulary(): Promise<Envelope<CommentsVocabulary>>;
  };

  dogs: {
    /** How a greyhound has run after different lengths of time off, shown beside how greyhounds generally run after the same break, because most dogs race weekly and have very few runs after a long one. Live Plus plan. */
    layoff(dogId: Id): Promise<Envelope<DogLayoff>>;
    /** Whether a greyhound is running quicker or slower over its recent races, each run measured against par for that track and distance, and the change reported beside the dog's own run-to-run variation so you can tell a trend from noise. Live Plus plan. */
    trend(dogId: Id, params?: DogsTrendParams): Promise<Envelope<DogTrend>>;
    /** Find greyhounds by name, sire, dam or sex, the entry point for dog IDs used across the form, entries, prices and head-to-head endpoints. */
    search(params?: DogsSearchParams): Promise<Envelope<Dog[]>>;
    /** A greyhound's full profile: identity, colour, breeding, seasonality and career statistics including per-grade record and days since last run. */
    get(dogId: Id): Promise<Envelope<Dog>>;
    /** A greyhound's complete race-by-race history, newest first: track, grade, distance, trap, position, price, sectional, run time and weight. */
    form(dogId: Id, params?: DogsFormParams): Promise<Envelope<DogRun[]>>;
    /** A greyhound's trial runs, newest first: track, trial grade (T1 to T4), distance, going, trap, position, times and weight. Great Britain. */
    trials(dogId: Id, params?: DogsTrialsParams): Promise<Envelope<DogTrial[]>>;
    /** A greyhound's declared upcoming runs: race, track, grade, distance, trap draw and track-local start time. */
    entries(dogId: Id): Promise<Envelope<DogEntry[]>>;
    /** Every historical run for a greyhound with its starting price and the exchange back and lay prices taken just before the off, factual market data across the dog's whole career. */
    prices(dogId: Id, params?: DogsPricesParams): Promise<Envelope<DogPrice[]>>;
    /** Compare two greyhounds directly: shared races, who finished ahead and how often, plus each dog's career record, the factual rivalry view. */
    headToHead(dogId: Id, rivalId: Id): Promise<Envelope<HeadToHead>>;
    /** How a greyhound RUNS a race rather than how fast: its average rank at the first bend, its average finish, and the gap between them. Positive means it passes runners, negative means it comes back to the field. Rebuilt nightly from every timed run. Live Plus plan. */
    pace(dogId: Id): Promise<Envelope<DogPace>>;
    /** Career splits for one greyhound: strike rate by distance, trap, track, grade, going and trainer, with best and average winning times in each, what tends to happen, rather than what happened. Narrow every split to one track and distance with track_id and distance_m. Live Plus plan. */
    stats(dogId: Id, params?: DogsStatsParams): Promise<Envelope<DogStats>>;
    /** Whether one greyhound is held as two records, such as an Irish and a British one: the ids already joined to this dog, and other records that may be the same dog, with what matches and whether it is confirmed. */
    identity(dogId: Id): Promise<Envelope<DogIdentity>>;
  };

  results: {
    /** Every greyhound race completed today across GB, AU and IE, most recent first, with finishing order, prices, times and dividends. */
    today(params?: ResultsTodayParams): Promise<Envelope<Race[]>>;
    /** Every greyhound race completed yesterday across GB, AU and IE, most recent first, with finishing order, prices, times and dividends. */
    yesterday(params?: ResultsYesterdayParams): Promise<Envelope<Race[]>>;
    /** Search historical greyhound results across the whole archive by date range, region, track, grade, distance, dog, trainer or owner. */
    search(params?: ResultsSearchParams): Promise<Envelope<Race[]>>;
    /** Count every completed race one way, by winning trap, the winner's price, going, favourite, month, track, distance or grade, with the share each group holds. */
    breakdown(params: ResultsBreakdownParams): Promise<Envelope<BreakdownRow[]>>;
    /** Results ordered by the moment they reached the pipeline, the polling companion to the WebSocket stream, with a since cursor for gapless catch-up. */
    latest(params?: ResultsLatestParams): Promise<Envelope<Race[]>>;
    /** Trainers, owners or dogs ranked by wins, runs or win rate over any period of up to a year, by country, track, distance or grade. */
    leaderboards(params?: ResultsLeaderboardsParams): Promise<Envelope<LeaderboardRow[]>>;
  };

  changes: {
    /** What changed on any race, in one list, oldest first: dogs withdrawn, reserves given a run, new traps, new start times and corrected results, each with its race, track and start time. */
    list(params?: ChangesListParams): Promise<Envelope<AnyChange[]>>;
    /** Every status change, result and card change that was sent on the stream and to webhooks in the last 30 days, oldest first, each with its event id, so a server that was down can read what it missed. */
    events(params?: ChangesEventsParams): Promise<Envelope<Event[]>>;
    /** Which past races, prices and dog ids have been corrected since a time you give, such as your last import: the race or dog, the fields that changed, when and why, oldest first. */
    corrections(params?: ChangesCorrectionsParams): Promise<Envelope<Correction[]>>;
  };

  meetings: {
    /** Find greyhound meetings by track-local date, region and track, each with a summary of the races staged at the fixture. */
    list(params?: MeetingsListParams): Promise<Envelope<Meeting[]>>;
    /** Today's greyhound fixtures across GB, AU and IE, each meeting with its full race list, resolved per track-local calendar day. */
    today(params?: MeetingsTodayParams): Promise<Envelope<Meeting[]>>;
    /** Which tracks raced on which days: one row per track per day with the number of meetings and races on each. Coverage as data, in a single call instead of one per day. */
    calendar(params?: MeetingsCalendarParams): Promise<Envelope<CalendarDay[]>>;
    /** A whole card as one unit: how fast the track actually ran, measured against the average winning time for each distance, and whether the published going agreed with it. Live Plus plan. */
    analysis(meetingId: Id): Promise<Envelope<MeetingAnalysis>>;
    /** One meeting in full: the track, the track-local date and every race staged at the fixture with grade, distance, start time and status. */
    get(meetingId: Id): Promise<Envelope<Meeting>>;
  };

  trainers: {
    /** Find greyhound trainers by name and get the trainer IDs used across the profile, runners and results endpoints. */
    search(params: TrainersSearchParams): Promise<Envelope<Trainer[]>>;
    /** A trainer's profile with factual aggregates: runners and wins over the last 12 months, strike rate and the per-track breakdown. */
    get(trainerId: Id): Promise<Envelope<Trainer>>;
    /** Every upcoming declared runner for a trainer across GB, AU and IE, with race, trap, grade, distance and track-local start time. */
    runners(trainerId: Id, params?: TrainersRunnersParams): Promise<Envelope<TrainerEntry[]>>;
    /** A trainer's historical results, newest first: every runner with race, position, price and time, filterable by date range. */
    results(trainerId: Id, params?: TrainersResultsParams): Promise<Envelope<TrainerRun[]>>;
    /** Strike rate for one trainer split by track, distance, trap and grade over a rolling window, answering how a yard performs AT A GIVEN TRACK, which a flat results list cannot. Live Plus plan. */
    stats(trainerId: Id, params?: TrainersStatsParams): Promise<Envelope<TrainerStats>>;
  };

  owners: {
    /** Find greyhound owners and syndicates by name, the entry point for owner IDs used on the owner profile endpoint. */
    search(params: OwnersSearchParams): Promise<Envelope<Owner[]>>;
    /** An owner or syndicate in full: registered greyhounds, upcoming entries and the results achieved under the ownership. */
    get(ownerId: Id): Promise<Envelope<Owner>>;
    /** Strike rate for one ownership by track, distance, trap and grade, and by trainer, the question only an owner can answer: which yards is this ownership actually winning with. Live Plus plan. */
    stats(ownerId: Id, params?: OwnersStatsParams): Promise<Envelope<OwnerStats>>;
  };

  tracks: {
    /** Every GB, AU and IE greyhound track that has raced in the last two weeks (courses currently running, not the all-time roster) with its region, IANA timezone, active flag, coordinates, the distances raced there and the grades it has actually carded in the last four weeks. */
    list(params?: TracksListParams): Promise<Envelope<Track[]>>;
    /** One track's record: name, region, timezone, coordinates, active status, every distance raced there and the grades carded in the last four weeks. */
    get(trackId: Id): Promise<Envelope<Track>>;
    /** Racecards and results at one track, filterable by track-local date range and lifecycle status. */
    races(trackId: Id, params?: TracksRacesParams): Promise<Envelope<Race[]>>;
    /** Descriptive statistics for a track: trap-by-trap win counts and percentages per distance, and the track record at each distance, recomputed nightly from results. */
    stats(trackId: Id): Promise<Envelope<TrackStats>>;
    /** Whether a trap wins more or less than it did: each trap's wins over the last 90 days beside the year before, at one distance, with the last twelve months one by one. */
    trapHistory(trackId: Id, params: TracksTrapHistoryParams): Promise<Envelope<TrapHistory>>;
    /** What a normal winning time and a normal sectional are at a track, for each distance and grade: the middle value and the range that half of them fall in, over any period of up to a year. */
    standardTimes(trackId: Id, params?: TracksStandardTimesParams): Promise<Envelope<StandardTime[]>>;
    /** The fastest runs over one distance at a track in any period, ranked by run time, by adjusted time or by first sectional, up to 50 of them, each with the dog, going, grade, race and date. */
    fastest(trackId: Id, params: TracksFastestParams): Promise<Envelope<FastestRun[]>>;
    /** What rain, wind and temperature usually do to run times at a track over one distance: the change in seconds for each band of weather, its likely range, and the runs, races and meetings behind it. */
    weatherEffect(trackId: Id, params: TracksWeatherEffectParams): Promise<Envelope<WeatherEffect>>;
  };

  sires: {
    /** Every sire we hold figures for, searchable by name and sortable by runs, strike rate, wins against the market, early pace or debut wins. Great Britain and Ireland. */
    list(params?: SiresListParams): Promise<Envelope<Parent[]>>;
    /** How a sire's offspring run: strike rate, wins against the market, early pace and debut wins, whole and split by region, distance, trap, age and track. Live Plus plan. */
    stats(sireId: Id): Promise<Envelope<ParentStats>>;
    /** Every recorded offspring of a sire with each dog's career aggregates, the pedigree view for greyhound breeding research. */
    progeny(sireId: Id, params?: SiresProgenyParams): Promise<Envelope<Progeny[]>>;
  };

  dams: {
    /** Every dam we hold figures for, searchable by name and sortable by runs, strike rate, wins against the market, early pace or debut wins. Great Britain and Ireland. */
    list(params?: DamsListParams): Promise<Envelope<Parent[]>>;
    /** How a dam's offspring run: strike rate, wins against the market, early pace and debut wins, whole and split by region, distance, trap, age and track. Live Plus plan. */
    stats(damId: Id): Promise<Envelope<ParentStats>>;
    /** Every recorded offspring of a dam with each dog's career aggregates, mirroring the sire progeny endpoint. */
    progeny(damId: Id, params?: DamsProgenyParams): Promise<Envelope<Progeny[]>>;
  };

  /** Live health of the data pipeline: last sync per region, races currently awaiting results, and 24-hour delay statistics, the same numbers shown on the public status page. */
  status(): Promise<Envelope<Status>>;
  /** Every track and day: races carded, run, resulted and abandoned, with anything we never received named. On every key. */
  coverage(params?: CoverageParams): Promise<Envelope<Coverage>>;
  /** Your own API key's consumption: requests today and this billing month, your plan's limits, and when each window resets. */
  usage(): Promise<Envelope<Usage>>;
  /** The size of the dataset, counted rather than claimed: how many dogs, trainers, owners and tracks exist, how many runs and meetings, how many pace profiles and trap tables have been built, and races by track and distance with the earliest and latest date and how many carry starting prices, exchange prices and sectionals. */
  archive(params?: ArchiveParams): Promise<Envelope<Archive>>;
  /** Decode tables for the whole API: race grades, regions and timezones, going descriptions and runner statuses. */
  reference(): Promise<Envelope<Reference>>;
  /** One answer by its id, such as faq_257. Nothing is counted. */
  faqAnswer(faqId: string): Promise<Envelope<FAQAnswer>>;
  /** Our own answers about keys, plans, limits, errors and the data. Nothing is counted. */
  faq(params?: FaqParams): Promise<Envelope<FAQAnswer[]>>;
  /** How full each field is at each track in each year: of the dogs that were placed, how many have a sectional, a going, a starting price or any of 15 fields. It also finds the tracks that have every field you need in every year you want to test. */
  archiveCompleteness(params?: ArchiveCompletenessParams): Promise<Envelope<FieldCompleteness[]>>;

  /** Call any path, for something this version has no method for. */
  request(method: string, path: string, opts?: { params?: Params }): Promise<Envelope>;

  /** Every item of a list, fetching the next page only when it is needed. */
  paginate<T, P extends object>(method: (params?: P) => Promise<Envelope<T[]>>, params?: P): AsyncGenerator<T, void, unknown>;
  paginate<T, P extends object>(method: (params: P) => Promise<Envelope<T[]>>, params: P): AsyncGenerator<T, void, unknown>;
  paginate<T = any>(path: string, params?: Params): AsyncGenerator<T, void, unknown>;
}

export default GreyhoundAPI;
