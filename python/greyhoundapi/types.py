"""Types of every answer, generated from the same endpoint list as the documentation.

Each is a plain ``dict`` at run time: nothing is converted and nothing is dropped.
Any field can be ``None`` when the figure is not known, and a field can be absent
where it does not apply (a race still to be run has no ``result``).
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, TypedDict, Union

class TrackRef(TypedDict, total=False):
    track_id: Optional[int]
    name: Optional[str]
    region: Optional[str]
    timezone: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]


class LocalTime(TypedDict, total=False):
    utc: Optional[str]
    local: Optional[str]


class Off(TypedDict, total=False):
    utc: Optional[str]
    delay_s: Optional[int]


class Freshness(TypedDict, total=False):
    first_seen: Optional[str]
    results_received: Optional[str]
    results_delay_s: Optional[int]
    updated: Optional[str]


class BeforeRace(TypedDict, total=False):
    rain_6h_mm: Optional[float]
    rain_24h_mm: Optional[float]
    wind_avg_6h_kph: Optional[float]


class Weather(TypedDict, total=False):
    hour_utc: Optional[str]
    temp_c: Optional[float]
    humidity_pct: Optional[float]
    wind_kph: Optional[float]
    gust_kph: Optional[float]
    wind_from: Optional[str]
    wind_deg: Optional[int]
    precip_mm: Optional[float]
    conditions: Optional[str]
    before_race: Optional[BeforeRace]
    source: Optional[str]


class TrainerRef(TypedDict, total=False):
    trainer_id: Optional[int]
    name: Optional[str]


class OwnerRef(TypedDict, total=False):
    owner_id: Optional[int]
    name: Optional[str]


class LastRace(TypedDict, total=False):
    race_id: Optional[int]
    start: Optional[str]
    kg: Optional[float]
    age_months: Optional[int]
    days_before: Optional[float]


class Weight(TypedDict, total=False):
    kg: Optional[float]
    status: Optional[str]
    last_race: Optional[LastRace]
    change_kg: Optional[float]


class StartingPrice(TypedDict, total=False):
    fraction: Optional[str]
    decimal: Optional[float]


class Margin(TypedDict, total=False):
    raw: Optional[str]
    lengths: Optional[float]


class Runner(TypedDict, total=False):
    trap: Optional[int]
    rug: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    sex: Optional[str]
    colour: Optional[str]
    born: Optional[str]
    age_months: Optional[int]
    sire: Optional[str]
    dam: Optional[str]
    trainer: Optional[TrainerRef]
    owner: Optional[OwnerRef]
    weight_kg: Optional[float]
    weight: Optional[Weight]
    handicap_metres: Optional[int]
    sp: Optional[StartingPrice]
    position: Optional[int]
    runner_status: Optional[str]
    btn: Optional[Margin]


class Betfair(TypedDict, total=False):
    selection_id: Optional[int]
    back_price: Optional[float]
    lay_price: Optional[float]
    last_update: Optional[str]


class ResultRunner(TypedDict, total=False):
    position: Optional[int]
    trap: Optional[int]
    rug: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    trainer: Optional[TrainerRef]
    sp: Optional[StartingPrice]
    btn: Optional[Margin]
    sectional_s: Optional[float]
    sectional_position: Optional[int]
    run_time_s: Optional[float]
    avg_speed_kmh: Optional[float]
    avg_speed_mph: Optional[float]
    adjusted_time_s: Optional[float]
    weight_kg: Optional[float]
    weight: Optional[Weight]
    betfair: Optional[Betfair]
    price_at: Optional[PriceAt]


class Received(TypedDict, total=False):
    utc: Optional[str]
    delay_s: Optional[int]


class RaceResult(TypedDict, total=False):
    result_status: Optional[str]
    positions: Optional[List[ResultRunner]]
    forecast_dividend: Optional[str]
    tricast_dividend: Optional[str]
    prize_money: Optional[str]
    off: Optional[Off]
    received: Optional[Received]
    weather: Optional[Weather]
    weather_absent: Optional[str]
    all_runners: Optional[List[DeclaredRunner]]


class Race(TypedDict, total=False):
    race_id: Optional[int]
    meeting_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    race_number: Optional[int]
    grade: Optional[str]
    class_letter: Optional[str]
    class_number: Optional[int]
    distance_m: Optional[int]
    race_type: Optional[str]
    is_handicap: Optional[bool]
    going: Optional[str]
    field_size: Optional[int]
    scheduled_start: Optional[LocalTime]
    start_time_known: Optional[bool]
    status: Optional[str]
    off: Optional[Off]
    freshness: Optional[Freshness]
    weather: Optional[Weather]
    runners: Optional[List[Runner]]
    result: Optional[RaceResult]
    weather_absent: Optional[str]


class RaceWeather(TypedDict, total=False):
    race_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    matched_on: Optional[str]
    weather: Optional[Weather]
    weather_absent: Optional[str]


class InRunning(TypedDict, total=False):
    summary: Optional[str]
    events: Optional[List[Dict[str, Optional[str]]]]


class Comment(TypedDict, total=False):
    in_running: Optional[InRunning]


class RaceCommentsRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    position: Optional[int]
    comments: Optional[Comment]


class RaceComments(TypedDict, total=False):
    race_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    race_number: Optional[int]
    scheduled_start: Optional[str]
    status: Optional[str]
    kind: Optional[str]
    runners: Optional[List[RaceCommentsRunner]]


class WriteupRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    position: Optional[int]
    line: Optional[str]


class Writeup(TypedDict, total=False):
    headline: Optional[str]
    preview: Optional[str]
    report: Optional[str]
    runners: Optional[List[WriteupRunner]]
    written_at: Optional[str]


class RaceWriteupDetail(TypedDict, total=False):
    race_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    race_number: Optional[int]
    scheduled_start: Optional[str]
    status: Optional[str]
    writeup: Optional[Writeup]


class RaceWriteupRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    position: Optional[int]
    line: Optional[str]


class RaceWriteup(TypedDict, total=False):
    race_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    race_number: Optional[int]
    scheduled_start: Optional[str]
    status: Optional[str]
    preview: Optional[str]
    written_at: Optional[str]
    headline: Optional[str]
    report: Optional[str]
    runners: Optional[List[RaceWriteupRunner]]


class CommentsVocabularyInRunning(TypedDict, total=False):
    regions: Optional[List[str]]
    events: Optional[Dict[str, Optional[str]]]
    places: Optional[Dict[str, Optional[str]]]
    about: Optional[str]


class PreRace(TypedDict, total=False):
    regions: Optional[List[str]]
    verdicts: Optional[Dict[str, Optional[str]]]
    traits: Optional[Dict[str, Optional[str]]]
    about: Optional[str]


class CommentsVocabulary(TypedDict, total=False):
    in_running: Optional[CommentsVocabularyInRunning]
    pre_race: Optional[PreRace]


class Result(TypedDict, total=False):
    received: Optional[str]
    delay_s: Optional[int]


class RaceStatus(TypedDict, total=False):
    race_id: Optional[int]
    status: Optional[str]
    scheduled_start: Optional[LocalTime]
    off: Optional[Off]
    results: Optional[Result]
    result_status: Optional[str]


class BucketDog(TypedDict, total=False):
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]
    avg_vs_par_s: Optional[float]
    note: Optional[str]


class Pace(TypedDict, total=False):
    avg_split_vs_par_s: Optional[float]
    avg_closing_vs_par_s: Optional[float]
    runs_with_sectional: Optional[float]


class AllDog(TypedDict, total=False):
    runs: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]
    avg_vs_par_s: Optional[float]
    pace: Optional[Pace]


class Bucket(TypedDict, total=False):
    days: Optional[str]
    description: Optional[str]
    dog: Optional[BucketDog]
    all_dogs: Optional[AllDog]


class Scope(TypedDict, total=False):
    min_runs_for_rate: Optional[float]
    population_window: Optional[str]
    note: Optional[str]


class DogLayoff(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    region: Optional[str]
    buckets: Optional[List[Bucket]]
    scope: Optional[Scope]
    note: Optional[str]


class Filter(TypedDict, total=False):
    track_id: Optional[int]
    distance_m: Optional[int]
    window: Optional[float]


class Run(TypedDict, total=False):
    date: Optional[str]
    track: Optional[str]
    distance_m: Optional[int]
    grade: Optional[str]
    trap: Optional[int]
    position: Optional[int]
    time_s: Optional[float]
    par_s: Optional[float]
    vs_par_s: Optional[float]
    sectional_s: Optional[float]


class Trend(TypedDict, total=False):
    runs: Optional[int]
    runs_with_par: Optional[float]
    window: Optional[str]
    vs_par_change_s: Optional[float]
    run_to_run_stdev_s: Optional[float]
    note: Optional[str]


class DogTrend(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    filter: Optional[Filter]
    runs: Optional[List[Run]]
    trend: Optional[Trend]
    note: Optional[str]


class Matching(TypedDict, total=False):
    axes: Optional[List[str]]
    relaxed: Optional[List[Any]]
    window: Optional[str]
    found: Optional[float]
    returned: Optional[float]
    note: Optional[str]


class DiffersOn(TypedDict, total=False):
    field: Optional[str]
    this: Optional[Union[str, float]]
    that: Optional[Union[str, float]]


class PrecedentResult(TypedDict, total=False):
    winner_trap: Optional[int]
    winning_time_s: Optional[float]
    vs_par_s: Optional[float]
    winner_sp_decimal: Optional[float]


class Precedent(TypedDict, total=False):
    race_id: Optional[int]
    date: Optional[str]
    grade: Optional[str]
    field_size: Optional[int]
    matched_on: Optional[List[str]]
    differs_on: Optional[List[DiffersOn]]
    result: Optional[PrecedentResult]


class RacePrecedents(TypedDict, total=False):
    race_id: Optional[int]
    track: Optional[TrackRef]
    distance_m: Optional[int]
    grade: Optional[str]
    field_size: Optional[int]
    going: Optional[float]
    matching: Optional[Matching]
    precedents: Optional[List[Precedent]]
    note: Optional[str]


class Field(TypedDict, total=False):
    runners: Optional[int]
    avg_first_split_s: Optional[float]
    with_split_figure: Optional[int]


class RaceFieldRunnerPace(TypedDict, total=False):
    avg_first_split_s: Optional[float]
    runs: Optional[int]


class Here(TypedDict, total=False):
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    scope: Optional[str]


class FromThisTrap(TypedDict, total=False):
    track_trap_win_pct: Optional[float]
    track_trap_runs: Optional[int]


class AtThisGrade(TypedDict, total=False):
    grade: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]


class Layoff(TypedDict, total=False):
    days_since_last_run: Optional[float]
    band: Optional[str]
    band_runs: Optional[int]
    band_wins: Optional[int]
    band_win_pct: Optional[float]


class RaceFieldRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    pace: Optional[RaceFieldRunnerPace]
    here: Optional[Here]
    from_this_trap: Optional[FromThisTrap]
    at_this_grade: Optional[AtThisGrade]
    layoff: Optional[Layoff]


class Thin(TypedDict, total=False):
    trap: Optional[int]
    dog_name: Optional[str]
    reason: Optional[str]
    min_runs: Optional[int]


class RaceField(TypedDict, total=False):
    race_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    distance_m: Optional[int]
    grade: Optional[str]
    is_handicap: Optional[bool]
    scheduled_start: Optional[LocalTime]
    field: Optional[Field]
    runners: Optional[List[RaceFieldRunner]]
    thin: Optional[List[Thin]]
    form_state_computed_utc: Optional[str]
    note: Optional[str]


class Trap(TypedDict, total=False):
    trap: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]


class TrapBias(TypedDict, total=False):
    sample_races: Optional[int]
    even_break_pct: Optional[float]
    traps: Optional[List[Trap]]
    note: Optional[str]


class WinningTime(TypedDict, total=False):
    sample_races: Optional[int]
    window: Optional[str]
    average_s: Optional[float]
    fastest_s: Optional[float]
    stdev_s: Optional[float]


class ConditionField(TypedDict, total=False):
    runners: Optional[int]
    avg_career_win_pct: Optional[float]
    avg_career_runs: Optional[float]
    least_experienced: Optional[float]
    most_experienced: Optional[float]


class Condition(TypedDict, total=False):
    trap_bias: Optional[TrapBias]
    winning_time: Optional[WinningTime]
    field: Optional[ConditionField]


class QuickestAway(TypedDict, total=False):
    trap: Optional[int]
    dog_name: Optional[str]


class SlowestAway(TypedDict, total=False):
    trap: Optional[int]
    dog_name: Optional[str]


class WithoutData(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    runs: Optional[int]
    reason: Optional[str]


class RaceAnalysisPaceScope(TypedDict, total=False):
    window: Optional[str]
    same_track: Optional[bool]
    same_distance: Optional[bool]
    handicaps: Optional[str]
    min_runs: Optional[int]
    note: Optional[str]


class RaceAnalysisPace(TypedDict, total=False):
    field_avg_first_split_s: Optional[float]
    spread_s: Optional[float]
    quickest_away: Optional[QuickestAway]
    slowest_away: Optional[SlowestAway]
    with_data: Optional[int]
    without_data: Optional[List[WithoutData]]
    scope: Optional[RaceAnalysisPaceScope]


class RaceAnalysisRunnerPace(TypedDict, total=False):
    avg_first_split_s: Optional[float]
    best_s: Optional[float]
    vs_field_s: Optional[float]
    runs: Optional[int]


class RaceAnalysisRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    pace: Optional[RaceAnalysisRunnerPace]


class RaceAnalysis(TypedDict, total=False):
    race_id: Optional[int]
    track: Optional[TrackRef]
    distance_m: Optional[int]
    grade: Optional[str]
    going: Optional[str]
    is_handicap: Optional[bool]
    conditions: Optional[Condition]
    pace: Optional[RaceAnalysisPace]
    runners: Optional[List[RaceAnalysisRunner]]
    note: Optional[str]


class EarlyPace(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    avg_first_split_s: Optional[float]
    best_s: Optional[float]
    runs: Optional[int]
    vs_field_s: Optional[float]


class RacePaceField(TypedDict, total=False):
    avg_first_split_s: Optional[float]
    spread_s: Optional[float]
    with_data: Optional[int]
    without_data: Optional[List[WithoutData]]


class RacePaceScope(TypedDict, total=False):
    window: Optional[str]
    same_track: Optional[bool]
    same_distance: Optional[bool]
    handicaps: Optional[str]
    min_runs: Optional[int]
    note: Optional[str]


class MapRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    split_rank: Optional[int]
    lengths_off_quickest: Optional[float]
    band: Optional[str]
    avg_first_split_s: Optional[float]
    runs: Optional[int]
    reason: Optional[str]


class Map(TypedDict, total=False):
    runners: Optional[List[MapRunner]]
    seconds_per_length: Optional[float]
    bands: Optional[str]
    note: Optional[str]


class RacePace(TypedDict, total=False):
    race_id: Optional[int]
    track: Optional[TrackRef]
    distance_m: Optional[int]
    grade: Optional[str]
    is_handicap: Optional[bool]
    early_pace: Optional[List[EarlyPace]]
    field: Optional[RacePaceField]
    scope: Optional[RacePaceScope]
    map: Optional[Map]
    note: Optional[str]


class RaceConditionsField(TypedDict, total=False):
    runners: Optional[int]
    avg_career_win_pct: Optional[float]
    avg_career_runs: Optional[float]
    least_experienced: Optional[float]
    most_experienced: Optional[float]


class RaceConditions(TypedDict, total=False):
    race_id: Optional[int]
    track: Optional[TrackRef]
    distance_m: Optional[int]
    grade: Optional[str]
    going: Optional[str]
    trap_bias: Optional[TrapBias]
    winning_time: Optional[WinningTime]
    field: Optional[RaceConditionsField]
    note: Optional[str]


class Form(TypedDict, total=False):
    race_id: Optional[int]
    date_local: Optional[str]
    track: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    trap: Optional[int]
    position: Optional[int]
    runner_status: Optional[str]
    btn: Optional[Margin]
    sp: Optional[StartingPrice]
    sectional_s: Optional[float]
    run_time_s: Optional[float]
    weight_kg: Optional[float]
    sectional_position: Optional[int]


class RaceFormRunner(TypedDict, total=False):
    trap: Optional[int]
    rug: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    sex: Optional[str]
    colour: Optional[str]
    born: Optional[str]
    age_months: Optional[int]
    sire: Optional[str]
    dam: Optional[str]
    trainer: Optional[TrainerRef]
    owner: Optional[OwnerRef]
    weight_kg: Optional[float]
    weight: Optional[Weight]
    handicap_metres: Optional[int]
    sp: Optional[StartingPrice]
    position: Optional[int]
    runner_status: Optional[str]
    btn: Optional[Margin]
    form: Optional[List[Form]]


class RaceForm(TypedDict, total=False):
    race_id: Optional[int]
    meeting_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    race_number: Optional[int]
    grade: Optional[str]
    class_letter: Optional[str]
    class_number: Optional[int]
    distance_m: Optional[int]
    race_type: Optional[str]
    is_handicap: Optional[bool]
    going: Optional[str]
    field_size: Optional[int]
    scheduled_start: Optional[LocalTime]
    start_time_known: Optional[bool]
    status: Optional[str]
    off: Optional[Off]
    freshness: Optional[Freshness]
    runners: Optional[List[RaceFormRunner]]
    result: Optional[RaceResult]


class RaceMarketRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    sp: Optional[StartingPrice]
    betfair: Optional[Betfair]


class RaceMarket(TypedDict, total=False):
    race_id: Optional[int]
    betfair_market_id: Optional[str]
    total_market_value: Optional[float]
    runners: Optional[List[RaceMarketRunner]]


class BreakdownRow(TypedDict, total=False):
    group: Optional[str]
    label: Optional[str]
    races: Optional[int]
    share_pct: Optional[float]
    ran: Optional[int]
    won: Optional[int]
    win_pct: Optional[float]
    even_pct: Optional[float]
    stakes: Optional[float]
    returned: Optional[float]
    return_per_1: Optional[float]
    hits: Optional[int]
    hit_pct: Optional[float]
    led_early: Optional[int]
    led_early_pct: Optional[float]
    led_early_won_pct: Optional[float]
    even_when_ran_pct: Optional[float]
    roi_pct: Optional[float]
    won_when_ran_pct: Optional[float]


class MeetingRace(TypedDict, total=False):
    race_id: Optional[int]
    race_number: Optional[int]
    grade: Optional[str]
    distance_m: Optional[int]
    scheduled_start: Optional[LocalTime]
    start_time_known: Optional[bool]
    status: Optional[str]
    field_size: Optional[int]


class Meeting(TypedDict, total=False):
    meeting_id: Optional[int]
    track: Optional[TrackRef]
    date_local: Optional[str]
    races: Optional[List[MeetingRace]]


class CalendarDay(TypedDict, total=False):
    date: Optional[str]
    track_id: Optional[int]
    track: Optional[str]
    region: Optional[str]
    meetings: Optional[int]
    races: Optional[int]


class TrackSpeed(TypedDict, total=False):
    measured_vs_par_s: Optional[float]
    spread_s: Optional[float]
    races_measured: Optional[float]
    published_going: Optional[float]
    published_implies_s: Optional[float]
    agreement_s: Optional[float]
    note: Optional[str]


class Fastest(TypedDict, total=False):
    race_id: Optional[int]
    vs_par_s: Optional[float]


class Summary(TypedDict, total=False):
    races: Optional[int]
    races_with_times: Optional[float]
    distances_m: Optional[List[int]]
    grades: Optional[List[str]]
    fastest: Optional[Fastest]


class TrapWins(TypedDict, total=False):
    trap: Optional[int]
    wins: Optional[int]


class MeetingAnalysisRace(TypedDict, total=False):
    race_id: Optional[int]
    race_number: Optional[int]
    grade: Optional[str]
    distance_m: Optional[int]
    winner_trap: Optional[int]
    winning_time_s: Optional[float]
    vs_par_s: Optional[float]


class MeetingAnalysis(TypedDict, total=False):
    meeting_id: Optional[int]
    track: Optional[TrackRef]
    date_local: Optional[str]
    track_speed: Optional[TrackSpeed]
    summary: Optional[Summary]
    trap_wins: Optional[List[TrapWins]]
    races: Optional[List[MeetingAnalysisRace]]
    note: Optional[str]


class ByGrade(TypedDict, total=False):
    grade: Optional[str]
    races: Optional[int]
    wins: Optional[int]


class Career(TypedDict, total=False):
    total_races: Optional[int]
    total_wins: Optional[int]
    win_pct: Optional[float]
    by_grade: Optional[List[ByGrade]]
    first_run: Optional[str]
    last_run: Optional[str]
    days_since_last_run: Optional[float]


class Dog(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    born: Optional[str]
    age_months: Optional[int]
    sex: Optional[str]
    colour: Optional[str]
    season: Optional[str]
    sire: Optional[str]
    dam: Optional[str]
    career: Optional[Career]
    match_type: Optional[str]
    match_score: Optional[float]


class DogRun(TypedDict, total=False):
    race_id: Optional[int]
    date_local: Optional[str]
    track: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    trap: Optional[int]
    position: Optional[int]
    runner_status: Optional[str]
    btn: Optional[Margin]
    sp: Optional[StartingPrice]
    sectional_s: Optional[float]
    run_time_s: Optional[float]
    weight_kg: Optional[float]
    sectional_position: Optional[int]


class DogTrial(TypedDict, total=False):
    trial_id: Optional[int]
    date_local: Optional[str]
    track: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    going: Optional[str]
    dogs: Optional[int]
    trap: Optional[int]
    position: Optional[int]
    btn: Optional[Margin]
    sectional_s: Optional[float]
    run_time_s: Optional[float]
    adjusted_time_s: Optional[float]
    weight_kg: Optional[float]


class DogEntry(TypedDict, total=False):
    race_id: Optional[int]
    track: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    trap: Optional[int]
    scheduled_start: Optional[LocalTime]


class DogPrice(TypedDict, total=False):
    race_id: Optional[int]
    date_local: Optional[str]
    track: Optional[str]
    position: Optional[int]
    sp: Optional[StartingPrice]
    betfair: Optional[Betfair]


class HeadToHeadDogCareer(TypedDict, total=False):
    total_races: Optional[int]
    total_wins: Optional[int]
    win_pct: Optional[float]


class HeadToHeadDog(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    career: Optional[HeadToHeadDogCareer]


class HeadToHeadRace(TypedDict, total=False):
    race_id: Optional[int]
    date_local: Optional[str]
    track: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    positions: Optional[Dict[str, Optional[float]]]


class HeadToHead(TypedDict, total=False):
    dogs: Optional[List[HeadToHeadDog]]
    shared_races: Optional[int]
    finished_ahead: Optional[Dict[str, Optional[float]]]
    races: Optional[List[HeadToHeadRace]]


class DogPaceDog(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]


class DogPacePace(TypedDict, total=False):
    runs: Optional[int]
    runs_full_field: Optional[float]
    profile: Optional[str]
    reliability: Optional[float]
    avg_bend_rank: Optional[float]
    avg_finish: Optional[float]
    position_gain: Optional[float]
    gain_consistency: Optional[float]
    led_at_bend: Optional[float]
    top_2_at_bend: Optional[float]
    win_rate: Optional[float]


class ByTrip(TypedDict, total=False):
    track: Optional[TrackRef]
    distance_m: Optional[int]
    runs: Optional[int]
    runs_full_field: Optional[float]
    profile: Optional[str]
    reliability: Optional[float]
    avg_bend_rank: Optional[float]
    avg_finish: Optional[float]
    position_gain: Optional[float]
    gain_consistency: Optional[float]
    led_at_bend: Optional[float]
    top_2_at_bend: Optional[float]
    win_rate: Optional[float]


class MinimumRun(TypedDict, total=False):
    overall: Optional[float]
    per_trip: Optional[float]


class Method(TypedDict, total=False):
    measured_from: Optional[str]
    minimum_runs: Optional[MinimumRun]
    note: Optional[str]
    position_gain: Optional[str]
    thresholds: Optional[Dict[str, Optional[str]]]


class DogPace(TypedDict, total=False):
    dog: Optional[DogPaceDog]
    pace: Optional[DogPacePace]
    by_trip: Optional[List[ByTrip]]
    method: Optional[Method]


class Overall(TypedDict, total=False):
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]
    first_run: Optional[str]
    last_run: Optional[str]


class ByDistance(TypedDict, total=False):
    distance_m: Optional[int]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]
    best_time_s: Optional[float]
    avg_time_s: Optional[float]


class ByTrap(TypedDict, total=False):
    trap: Optional[int]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]


class ByTrack(TypedDict, total=False):
    track: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]


class DogStatsByGrade(TypedDict, total=False):
    grade: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]


class ByGoing(TypedDict, total=False):
    going: Optional[str]
    going_values: Optional[List[float]]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]


class ByTrainer(TypedDict, total=False):
    trainer: Optional[TrainerRef]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]
    avg_vs_par_s: Optional[float]
    first_run: Optional[str]
    last_run: Optional[str]
    note: Optional[str]


class DogStatsFilter(TypedDict, total=False):
    track_id: Optional[int]
    distance_m: Optional[int]
    grade: Optional[str]
    trap: Optional[int]
    last_n: Optional[int]
    date_from: Optional[str]
    date_to: Optional[str]
    group_by: Optional[str]


class Missing(TypedDict, total=False):
    starts: Optional[int]
    no_position: Optional[int]
    no_trap: Optional[int]
    no_going: Optional[int]
    no_grade: Optional[int]
    no_distance: Optional[int]
    note: Optional[str]


class DogStats(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    overall: Optional[Overall]
    by_distance: Optional[List[ByDistance]]
    by_trap: Optional[List[ByTrap]]
    by_track: Optional[List[ByTrack]]
    by_grade: Optional[List[DogStatsByGrade]]
    by_going: Optional[List[ByGoing]]
    by_trainer: Optional[List[ByTrainer]]
    filter: Optional[DogStatsFilter]
    note: Optional[str]
    calculated_at: Optional[str]
    calculated_from: Optional[str]
    missing: Optional[Missing]
    by_period: Optional[List[StatsPeriod]]
    by_light: Optional[Any]
    by_rain: Optional[Any]
    by_comment: Optional[Any]


class TrainerFiguresByTrack(TypedDict, total=False):
    track: Optional[str]
    runners: Optional[int]
    wins: Optional[int]


class TrainerFigures(TypedDict, total=False):
    runners_12m: Optional[float]
    wins_12m: Optional[float]
    win_pct_12m: Optional[float]
    by_track: Optional[List[TrainerFiguresByTrack]]


class Trainer(TypedDict, total=False):
    trainer_id: Optional[int]
    name: Optional[str]
    slug: Optional[str]
    regions: Optional[List[str]]
    stats: Optional[TrainerFigures]
    match_type: Optional[str]
    match_score: Optional[float]


class TrainerEntry(TypedDict, total=False):
    race_id: Optional[int]
    track: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    scheduled_start: Optional[LocalTime]


class TrainerRun(TypedDict, total=False):
    dog_id: Optional[int]
    dog_name: Optional[str]
    race_id: Optional[int]
    date_local: Optional[str]
    track: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    trap: Optional[int]
    position: Optional[int]
    runner_status: Optional[str]
    btn: Optional[Margin]
    sp: Optional[StartingPrice]
    sectional_s: Optional[float]
    run_time_s: Optional[float]
    weight_kg: Optional[float]
    sectional_position: Optional[int]


class TrainerStatsByGrade(TypedDict, total=False):
    grade: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]


class TrainerStats(TypedDict, total=False):
    trainer_id: Optional[int]
    name: Optional[str]
    window_months: Optional[int]
    track_id: Optional[int]
    overall: Optional[Overall]
    by_track: Optional[List[ByTrack]]
    by_distance: Optional[List[ByDistance]]
    by_going: Optional[List[ByGoing]]
    by_trap: Optional[List[ByTrap]]
    by_grade: Optional[List[TrainerStatsByGrade]]
    calculated_at: Optional[str]
    calculated_from: Optional[str]
    missing: Optional[Missing]
    by_period: Optional[List[StatsPeriod]]
    filter: Optional[DogStatsFilter]


class OwnerDog(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]


class Owner(TypedDict, total=False):
    owner_id: Optional[int]
    name: Optional[str]
    slug: Optional[str]
    dogs: Optional[List[OwnerDog]]


class OwnerStatsByTrainer(TypedDict, total=False):
    trainer: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]


class OwnerStatsByGrade(TypedDict, total=False):
    grade: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_pct: Optional[float]
    place_pct: Optional[float]


class OwnerStats(TypedDict, total=False):
    owner_id: Optional[int]
    name: Optional[str]
    window_months: Optional[int]
    track_id: Optional[int]
    overall: Optional[Overall]
    by_trainer: Optional[List[OwnerStatsByTrainer]]
    by_track: Optional[List[ByTrack]]
    by_distance: Optional[List[ByDistance]]
    by_going: Optional[List[ByGoing]]
    by_trap: Optional[List[ByTrap]]
    by_grade: Optional[List[OwnerStatsByGrade]]
    calculated_at: Optional[str]
    calculated_from: Optional[str]
    missing: Optional[Missing]


class Coordinates(TypedDict, total=False):
    latitude: Optional[float]
    longitude: Optional[float]
    of: Optional[str]


class Track(TypedDict, total=False):
    track_id: Optional[int]
    name: Optional[str]
    slug: Optional[str]
    region: Optional[str]
    timezone: Optional[str]
    active: Optional[bool]
    distances: Optional[List[float]]
    coordinates: Optional[Coordinates]
    grades: Optional[List[str]]


class TrapStat(TypedDict, total=False):
    distance_m: Optional[int]
    races: Optional[int]
    traps: Optional[List[Trap]]


class Record(TypedDict, total=False):
    distance_m: Optional[int]
    time_s: Optional[float]
    dog_id: Optional[int]
    dog_name: Optional[str]
    date_local: Optional[str]


class TrackStats(TypedDict, total=False):
    track_id: Optional[int]
    name: Optional[str]
    trap_stats: Optional[List[TrapStat]]
    records: Optional[List[Record]]


class Parent(TypedDict, total=False):
    sire_id: Optional[int]
    name: Optional[str]
    offspring: Optional[int]
    active_offspring: Optional[int]
    first_run: Optional[str]
    last_run: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    place_pct: Optional[float]
    priced_runs: Optional[int]
    priced_wins: Optional[int]
    expected_wins: Optional[float]
    actual_vs_expected: Optional[float]
    timed_runs: Optional[int]
    early_pace_pct: Optional[float]
    debut_runs: Optional[int]
    debut_wins: Optional[int]
    debut_win_pct: Optional[float]
    dam_id: Optional[int]


class ParentStatsOverall(TypedDict, total=False):
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    place_pct: Optional[float]
    priced_runs: Optional[int]
    priced_wins: Optional[int]
    expected_wins: Optional[float]
    actual_vs_expected: Optional[float]
    timed_runs: Optional[int]
    early_pace_pct: Optional[float]
    debut_runs: Optional[int]
    debut_wins: Optional[int]
    debut_win_pct: Optional[float]


class ByRegion(TypedDict, total=False):
    region: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    place_pct: Optional[float]
    priced_runs: Optional[int]
    priced_wins: Optional[int]
    expected_wins: Optional[float]
    actual_vs_expected: Optional[float]
    timed_runs: Optional[int]
    early_pace_pct: Optional[float]
    debut_runs: Optional[int]
    debut_wins: Optional[int]
    debut_win_pct: Optional[float]


class ParentStatsByDistance(TypedDict, total=False):
    band: Optional[str]
    metres: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    place_pct: Optional[float]
    priced_runs: Optional[int]
    priced_wins: Optional[int]
    expected_wins: Optional[float]
    actual_vs_expected: Optional[float]
    timed_runs: Optional[int]
    early_pace_pct: Optional[float]
    debut_runs: Optional[int]
    debut_wins: Optional[int]
    debut_win_pct: Optional[float]


class ParentStatsByTrap(TypedDict, total=False):
    traps: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    place_pct: Optional[float]
    priced_runs: Optional[int]
    priced_wins: Optional[int]
    expected_wins: Optional[float]
    actual_vs_expected: Optional[float]
    timed_runs: Optional[int]
    early_pace_pct: Optional[float]
    debut_runs: Optional[int]
    debut_wins: Optional[int]
    debut_win_pct: Optional[float]


class ByAge(TypedDict, total=False):
    age: Optional[str]
    label: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    place_pct: Optional[float]
    priced_runs: Optional[int]
    priced_wins: Optional[int]
    expected_wins: Optional[float]
    actual_vs_expected: Optional[float]
    timed_runs: Optional[int]
    early_pace_pct: Optional[float]
    debut_runs: Optional[int]
    debut_wins: Optional[int]
    debut_win_pct: Optional[float]


class ParentStatsByTrack(TypedDict, total=False):
    track: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    place_pct: Optional[float]
    priced_runs: Optional[int]
    priced_wins: Optional[int]
    expected_wins: Optional[float]
    actual_vs_expected: Optional[float]
    timed_runs: Optional[int]
    early_pace_pct: Optional[float]
    debut_runs: Optional[int]
    debut_wins: Optional[int]
    debut_win_pct: Optional[float]


class TopOffspring(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    win_pct: Optional[float]
    places: Optional[int]
    first_run: Optional[str]
    last_run: Optional[str]


class ParentStatsMissing(TypedDict, total=False):
    offspring_held: Optional[float]
    offspring_unraced: Optional[float]
    note: Optional[str]


class ParentStats(TypedDict, total=False):
    sire_id: Optional[int]
    name: Optional[str]
    kind: Optional[str]
    offspring: Optional[int]
    active_offspring: Optional[int]
    first_run: Optional[str]
    last_run: Optional[str]
    overall: Optional[ParentStatsOverall]
    by_region: Optional[List[ByRegion]]
    by_distance: Optional[List[ParentStatsByDistance]]
    by_trap: Optional[List[ParentStatsByTrap]]
    by_age: Optional[List[ByAge]]
    by_track: Optional[List[ParentStatsByTrack]]
    top_offspring: Optional[List[TopOffspring]]
    calculated_at: Optional[str]
    calculated_from: Optional[str]
    missing: Optional[ParentStatsMissing]
    dam_id: Optional[int]


class ProgenyCareer(TypedDict, total=False):
    total_races: Optional[int]
    total_wins: Optional[int]
    win_pct: Optional[float]


class Progeny(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    dam: Optional[str]
    career: Optional[ProgenyCareer]
    sire: Optional[str]


class Delay24h(TypedDict, total=False):
    median_s: Optional[float]
    p95_s: Optional[float]


class Region(TypedDict, total=False):
    region: Optional[str]
    last_sync: Optional[str]
    races_awaiting_results: Optional[float]
    delay_24h: Optional[Delay24h]


class Status(TypedDict, total=False):
    regions: Optional[List[Region]]


class NotCarried(TypedDict, total=False):
    venues: Optional[float]
    listed: Optional[float]


class CoverageRegion(TypedDict, total=False):
    region: Optional[str]
    checked: Optional[bool]
    tracks: Optional[float]
    carded: Optional[float]
    run: Optional[float]
    resulted: Optional[float]
    abandoned: Optional[float]
    pending: Optional[float]
    listed: Optional[float]
    missing: Optional[float]
    unlisted: Optional[float]
    before_list: Optional[float]
    not_carried: Optional[NotCarried]


class CoverageTrack(TypedDict, total=False):
    track_id: Optional[int]
    name: Optional[str]
    region: Optional[str]
    carried: Optional[bool]
    carded: Optional[float]
    run: Optional[float]
    resulted: Optional[float]
    abandoned: Optional[float]
    pending: Optional[float]
    checked: Optional[bool]
    listed: Optional[float]
    missing: Optional[float]
    unlisted: Optional[float]
    before_list: Optional[float]


class Coverage(TypedDict, total=False):
    date: Optional[str]
    regions: Optional[List[CoverageRegion]]
    tracks: Optional[List[CoverageTrack]]


class Minute(TypedDict, total=False):
    used: Optional[int]
    limit: Optional[int]
    resets: Optional[str]


class Today(TypedDict, total=False):
    used: Optional[int]


class Month(TypedDict, total=False):
    used: Optional[int]
    limit: Optional[int]
    resets: Optional[str]


class Usage(TypedDict, total=False):
    key_prefix: Optional[str]
    plan: Optional[str]
    minute: Optional[Minute]
    today: Optional[Today]
    month: Optional[Month]


class ComputedUtc(TypedDict, total=False):
    utc: Optional[str]
    local: Optional[str]


class Entitie(TypedDict, total=False):
    name: Optional[str]
    count: Optional[int]
    serves: Optional[str]
    note: Optional[str]


class TotalCoverage(TypedDict, total=False):
    with_sp: Optional[int]
    with_betfair: Optional[int]
    with_sectionals: Optional[int]


class Total(TypedDict, total=False):
    races: Optional[int]
    runners: Optional[int]
    first_race: Optional[str]
    last_race: Optional[str]
    coverage: Optional[TotalCoverage]


class ArchiveTrackCoverage(TypedDict, total=False):
    with_sp: Optional[int]
    with_betfair: Optional[int]
    with_sectionals: Optional[int]


class Distance(TypedDict, total=False):
    distance_m: Optional[int]
    races: Optional[int]
    with_betfair: Optional[int]


class ArchiveTrack(TypedDict, total=False):
    track_id: Optional[int]
    name: Optional[str]
    region: Optional[str]
    races: Optional[int]
    runners: Optional[int]
    first_race: Optional[str]
    last_race: Optional[str]
    coverage: Optional[ArchiveTrackCoverage]
    distances: Optional[List[Distance]]


class Archive(TypedDict, total=False):
    computed_utc: Optional[ComputedUtc]
    entities: Optional[List[Entitie]]
    totals: Optional[Total]
    tracks: Optional[List[ArchiveTrack]]
    fields: Optional[List[ArchiveField]]
    race_counts: Optional[Any]


class ReferenceRegion(TypedDict, total=False):
    code: Optional[str]
    name: Optional[str]


class Reference(TypedDict, total=False):
    regions: Optional[List[ReferenceRegion]]
    race_statuses: Optional[List[str]]
    runner_statuses: Optional[List[str]]


Meta = TypedDict("Meta", {
    "request_id": Optional[str],
    "data_as_of": Optional[str],
    "count": Optional[int],
    "next_cursor": Optional[str],
    "page": Optional[int],
    "per_page": Optional[int],
    "total": Optional[int],
    "total_pages": Optional[int],
    "next_page": Optional[int],
    "prev_page": Optional[int],
    "unresolved": Optional[Any],
    "by": Optional[str],
    "span": Optional[str],
    "region": Optional[str],
    "track": Optional[str],
    "distance_m": Optional[int],
    "races": Optional[int],
    "from": Optional[str],
    "to": Optional[str],
    "sample": Optional[Any],
    "built_at": Optional[str],
    "counted": Optional[str],
    "date_from": Optional[str],
    "date_to": Optional[str],
    "filter": Optional[Any],
    "coverage": Optional[Any],
    "list": Optional[Any],
    "updated": Optional[str],
    "rebuilt": Optional[str],
    "total_capped": Optional[bool],
    "truncated": Optional[bool],
    "note": Optional[str],
    "described": Optional[int],
    "runners": Optional[int],
    "vocabulary": Optional[str],
    "available": Optional[bool],
    "writeups_from": Optional[Any],
    "hours": Optional[int],
    "date": Optional[str],
    "races_in_window": Optional[int],
    "with_preview": Optional[int],
    "with_writeup": Optional[int],
    "runs_requested": Optional[int],
    "form_lines": Optional[int],
    "form_cutoff": Optional[LocalTime],
    "early_pace": Optional[Any],
    "even_pct": Optional[float],
    "fields": Optional[Any],
    "months": Optional[Any],
    "grades": Optional[Any],
    "comment_scan": Optional[Any],
}, total=False)


class DogName(TypedDict, total=False):
    dog_id: Optional[int]
    dog_name: Optional[str]


class ChangedPosition(TypedDict, total=False):
    position: Optional[int]
    trap: Optional[int]
    dog_id: Optional[int]
    run_time_s: Optional[float]
    sectional_s: Optional[float]


class RaceChange(TypedDict, total=False):
    at: Optional[str]
    type: Optional[str]
    trap: Optional[int]
    previous_trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    replaced_by: Optional[DogName]
    replaces: Optional[DogName]
    result_status: Optional[str]
    previous_result_status: Optional[str]
    changed_fields: Optional[List[str]]
    positions: Optional[List[ChangedPosition]]


class NextTimeOut(TypedDict, total=False):
    finished: Optional[int]
    run_again: Optional[int]
    not_yet_run: Optional[int]
    won: Optional[int]
    win_pct: Optional[float]
    usual_won: Optional[float]
    usual_win_pct: Optional[float]


class NextRunsComparedWith(TypedDict, total=False):
    region: Optional[str]
    grade: Optional[str]
    distance_from_m: Optional[int]
    distance_to_m: Optional[int]
    from_month: Optional[str]
    to_month: Optional[str]
    next_runs: Optional[int]
    widened: Optional[Any]


class NextRun(TypedDict, total=False):
    race_id: Optional[int]
    date_local: Optional[str]
    region: Optional[str]
    track: Optional[Any]
    grade: Optional[str]
    distance_m: Optional[int]
    runners: Optional[int]
    position: Optional[int]
    runner_status: Optional[str]


class NextRunsRunner(TypedDict, total=False):
    position: Optional[int]
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    run_again: Optional[int]
    next_runs: Optional[List[NextRun]]


class RaceNextRuns(TypedDict, total=False):
    race_id: Optional[int]
    region: Optional[str]
    track: Optional[TrackRef]
    date_local: Optional[str]
    grade: Optional[str]
    distance_m: Optional[int]
    so_far: Optional[Any]
    verdict: Optional[str]
    next_time_out: Optional[NextTimeOut]
    compared_with: Optional[NextRunsComparedWith]
    runners: Optional[List[NextRunsRunner]]


class PriceReading(TypedDict, total=False):
    read_at: Optional[str]
    seconds_before_off: Optional[float]
    back_price: Optional[float]
    lay_price: Optional[float]


class MarketHistoryRunner(TypedDict, total=False):
    dog_id: Optional[int]
    dog_name: Optional[str]
    trap: Optional[int]
    prices: Optional[List[PriceReading]]


class RaceMarketHistory(TypedDict, total=False):
    race_id: Optional[int]
    scheduled_start: Optional[LocalTime]
    off: Optional[Off]
    runners: Optional[List[MarketHistoryRunner]]


class CurrentMarketRunner(TypedDict, total=False):
    trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    back_price: Optional[float]
    lay_price: Optional[float]
    last_update: Optional[str]


class CurrentMarket(TypedDict, total=False):
    race_id: Optional[int]
    track: Optional[TrackRef]
    race_number: Optional[int]
    scheduled_start: Optional[LocalTime]
    status: Optional[str]
    runners: Optional[List[CurrentMarketRunner]]


TrapHistoryPeriod = TypedDict(
    "TrapHistoryPeriod",
    {"from": Optional[str], "to": Optional[str], "races": Optional[int]},
    total=False,
)


class TrapHistoryFigures(TypedDict, total=False):
    ran: Optional[int]
    won: Optional[int]
    expected: Optional[float]
    won_when_ran_pct: Optional[float]
    even_when_ran_pct: Optional[float]


class TrapHistoryTrap(TypedDict, total=False):
    trap: Optional[int]
    verdict: Optional[str]
    direction: Optional[str]
    chance_pct: Optional[float]
    recent: Optional[TrapHistoryFigures]
    before: Optional[TrapHistoryFigures]


class TrapHistoryMonthTrap(TypedDict, total=False):
    trap: Optional[int]
    ran: Optional[int]
    won: Optional[int]
    expected: Optional[float]


class TrapHistoryMonth(TypedDict, total=False):
    month: Optional[str]
    races: Optional[int]
    traps: Optional[List[TrapHistoryMonthTrap]]


class TrapHistory(TypedDict, total=False):
    track_id: Optional[int]
    name: Optional[str]
    region: Optional[str]
    distance_m: Optional[int]
    verdict: Optional[str]
    answer: Optional[str]
    note: Optional[str]
    recent: Optional[TrapHistoryPeriod]
    before: Optional[TrapHistoryPeriod]
    traps: Optional[List[TrapHistoryTrap]]
    months: Optional[List[TrapHistoryMonth]]


class AnyChange(TypedDict, total=False):
    at: Optional[str]
    type: Optional[str]
    race_id: Optional[int]
    track: Optional[TrackRef]
    race_number: Optional[int]
    scheduled_start: Optional[str]
    trap: Optional[int]
    previous_trap: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    replaced_by: Optional[DogName]
    replaces: Optional[DogName]
    result_status: Optional[str]
    previous_result_status: Optional[str]
    changed_fields: Optional[List[str]]
    positions: Optional[List[ChangedPosition]]


class EventRunner(TypedDict, total=False):
    dog_id: Optional[int]
    dog_name: Optional[str]
    trap: Optional[int]
    runner_status: Optional[str]
    trainer_id: Optional[int]


class Event(TypedDict, total=False):
    event_id: Optional[str]
    event: Optional[str]
    channel: Optional[str]
    race_id: Optional[int]
    track: Optional[str]
    status: Optional[str]
    previous_status: Optional[str]
    scheduled_start: Optional[str]
    ts: Optional[str]
    results_delay_s: Optional[int]
    result_status: Optional[str]
    previous_result_status: Optional[str]
    changed_fields: Optional[List[str]]
    positions: Optional[List[ChangedPosition]]
    field_size: Optional[int]
    new: Optional[bool]
    runners: Optional[List[EventRunner]]


class Correction(TypedDict, total=False):
    corrected_at: Optional[str]
    type: Optional[str]
    race_id: Optional[int]
    race_date: Optional[str]
    region: Optional[str]
    track_id: Optional[int]
    dog_id: Optional[int]
    old_dog_id: Optional[int]
    new_dog_id: Optional[int]
    kept_race_id: Optional[int]
    changed_fields: Optional[List[str]]
    reason: Optional[str]


class LeaderboardRow(TypedDict, total=False):
    rank: Optional[int]
    trainer_id: Optional[int]
    owner_id: Optional[int]
    dog_id: Optional[int]
    name: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_rate: Optional[float]


class DogMatch(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    born: Optional[str]
    sex: Optional[str]
    sire: Optional[str]
    dam: Optional[str]
    regions: Optional[List[str]]
    first_run: Optional[str]
    last_run: Optional[str]
    matched_on: Optional[List[str]]
    confirmed: Optional[bool]


class DogIdentity(TypedDict, total=False):
    dog_id: Optional[int]
    name: Optional[str]
    born: Optional[str]
    sex: Optional[str]
    sire: Optional[str]
    dam: Optional[str]
    regions: Optional[List[str]]
    first_run: Optional[str]
    last_run: Optional[str]
    joined_dog_ids: Optional[List[int]]
    possible_matches: Optional[List[DogMatch]]


class StandardTime(TypedDict, total=False):
    distance_m: Optional[int]
    grade: Optional[str]
    race_type: Optional[str]
    races: Optional[int]
    races_with_time: Optional[int]
    median_winning_time_s: Optional[float]
    lower_quartile_s: Optional[float]
    upper_quartile_s: Optional[float]
    median_sectional_s: Optional[float]
    sectional_lower_quartile_s: Optional[float]
    sectional_upper_quartile_s: Optional[float]
    runners: Optional[int]
    runners_with_sectional: Optional[int]
    sectional_coverage_pct: Optional[float]


class FastestRun(TypedDict, total=False):
    rank: Optional[int]
    dog_id: Optional[int]
    dog_name: Optional[str]
    run_time_s: Optional[float]
    adjusted_time_s: Optional[float]
    sectional_s: Optional[float]
    going: Optional[str]
    grade: Optional[str]
    race_id: Optional[int]
    date: Optional[str]


class WeatherBand(TypedDict, total=False):
    band: Optional[str]
    change_s: Optional[float]
    low_s: Optional[float]
    high_s: Optional[float]
    clear: Optional[bool]
    runs: Optional[int]
    races: Optional[int]
    meetings: Optional[int]


WeatherEffect = TypedDict(
    "WeatherEffect",
    {
        "track_id": Optional[int],
        "name": Optional[str],
        "region": Optional[str],
        "distance_m": Optional[int],
        "verdict": Optional[str],
        "answer": Optional[str],
        "from": Optional[str],
        "to": Optional[str],
        "runs": Optional[int],
        "races": Optional[int],
        "meetings": Optional[int],
        "rain": Optional[List[WeatherBand]],
        "wind": Optional[List[WeatherBand]],
        "temperature": Optional[List[WeatherBand]],
        "tested": Optional[Any],
        "note": Optional[str],
    },
    total=False,
)


class WhyEmpty(TypedDict, total=False):
    code: Optional[str]
    text: Optional[str]


class FieldCompleteness(TypedDict, total=False):
    region: Optional[str]
    track_id: Optional[int]
    track_name: Optional[str]
    distance_m: Optional[int]
    year: Optional[int]
    field: Optional[str]
    races: Optional[int]
    placed_runners: Optional[int]
    runners_with_value: Optional[int]
    share_filled: Optional[float]
    years: Optional[Any]
    lowest_share: Optional[float]
    lowest_year: Optional[int]
    why_empty: Optional[WhyEmpty]
    counted_utc: Optional[str]


class FAQAnswer(TypedDict, total=False):
    id: Optional[str]
    group: Optional[str]
    question: Optional[str]
    answer: Optional[str]
    url: Optional[str]
    updated_at: Optional[str]


class PriceAt(TypedDict, total=False):
    back_price: Optional[float]
    lay_price: Optional[float]
    read_at: Optional[str]
    seconds_before_off: Optional[float]


class DeclaredRunner(TypedDict, total=False):
    dog_id: Optional[int]
    dog_name: Optional[str]
    trap: Optional[int]
    rug: Optional[int]
    runner_status: Optional[str]
    position: Optional[int]
    btn: Optional[Margin]
    run_time_s: Optional[float]
    adjusted_time_s: Optional[float]
    sectional_s: Optional[float]
    sp: Optional[StartingPrice]
    weight_kg: Optional[float]
    trainer: Optional[TrainerRef]
    price_at: Optional[PriceAt]


class StatsPeriod(TypedDict, total=False):
    period: Optional[str]
    runs: Optional[int]
    wins: Optional[int]
    places: Optional[int]
    win_rate: Optional[float]
    first_run: Optional[str]
    last_run: Optional[str]


class ArchiveField(TypedDict, total=False):
    region: Optional[str]
    field: Optional[str]
    first_date: Optional[str]
    mostly_from: Optional[int]


class RaceListResponse(TypedDict):
    meta: Meta
    data: List[Race]


class RaceResponse(TypedDict):
    meta: Meta
    data: Race


class RunnerListResponse(TypedDict):
    meta: Meta
    data: List[Runner]


class RaceWeatherResponse(TypedDict):
    meta: Meta
    data: RaceWeather


class RaceCommentsResponse(TypedDict):
    meta: Meta
    data: RaceComments


class RaceWriteupDetailResponse(TypedDict):
    meta: Meta
    data: RaceWriteupDetail


class RaceWriteupListResponse(TypedDict):
    meta: Meta
    data: List[RaceWriteup]


class CommentsVocabularyResponse(TypedDict):
    meta: Meta
    data: CommentsVocabulary


class RaceStatusResponse(TypedDict):
    meta: Meta
    data: RaceStatus


class DogLayoffResponse(TypedDict):
    meta: Meta
    data: DogLayoff


class DogTrendResponse(TypedDict):
    meta: Meta
    data: DogTrend


class RacePrecedentsResponse(TypedDict):
    meta: Meta
    data: RacePrecedents


class RaceFieldResponse(TypedDict):
    meta: Meta
    data: RaceField


class RaceAnalysisResponse(TypedDict):
    meta: Meta
    data: RaceAnalysis


class RacePaceResponse(TypedDict):
    meta: Meta
    data: RacePace


class RaceConditionsResponse(TypedDict):
    meta: Meta
    data: RaceConditions


class RaceFormResponse(TypedDict):
    meta: Meta
    data: RaceForm


class RaceMarketResponse(TypedDict):
    meta: Meta
    data: RaceMarket


class RaceChangeListResponse(TypedDict):
    meta: Meta
    data: List[RaceChange]


class RaceNextRunsResponse(TypedDict):
    meta: Meta
    data: RaceNextRuns


class RaceMarketHistoryResponse(TypedDict):
    meta: Meta
    data: RaceMarketHistory


class CurrentMarketListResponse(TypedDict):
    meta: Meta
    data: List[CurrentMarket]


class TrapHistoryResponse(TypedDict):
    meta: Meta
    data: TrapHistory


class AnyChangeListResponse(TypedDict):
    meta: Meta
    data: List[AnyChange]


class EventListResponse(TypedDict):
    meta: Meta
    data: List[Event]


class CorrectionListResponse(TypedDict):
    meta: Meta
    data: List[Correction]


class LeaderboardRowListResponse(TypedDict):
    meta: Meta
    data: List[LeaderboardRow]


class DogIdentityResponse(TypedDict):
    meta: Meta
    data: DogIdentity


class StandardTimeListResponse(TypedDict):
    meta: Meta
    data: List[StandardTime]


class FastestRunListResponse(TypedDict):
    meta: Meta
    data: List[FastestRun]


class WeatherEffectResponse(TypedDict):
    meta: Meta
    data: WeatherEffect


class FieldCompletenessListResponse(TypedDict):
    meta: Meta
    data: List[FieldCompleteness]


class FAQAnswerListResponse(TypedDict):
    meta: Meta
    data: List[FAQAnswer]


class FAQAnswerResponse(TypedDict):
    meta: Meta
    data: FAQAnswer


class BreakdownRowListResponse(TypedDict):
    meta: Meta
    data: List[BreakdownRow]


class MeetingListResponse(TypedDict):
    meta: Meta
    data: List[Meeting]


class CalendarDayListResponse(TypedDict):
    meta: Meta
    data: List[CalendarDay]


class MeetingAnalysisResponse(TypedDict):
    meta: Meta
    data: MeetingAnalysis


class MeetingResponse(TypedDict):
    meta: Meta
    data: Meeting


class DogListResponse(TypedDict):
    meta: Meta
    data: List[Dog]


class DogResponse(TypedDict):
    meta: Meta
    data: Dog


class DogRunListResponse(TypedDict):
    meta: Meta
    data: List[DogRun]


class DogTrialListResponse(TypedDict):
    meta: Meta
    data: List[DogTrial]


class DogEntryListResponse(TypedDict):
    meta: Meta
    data: List[DogEntry]


class DogPriceListResponse(TypedDict):
    meta: Meta
    data: List[DogPrice]


class HeadToHeadResponse(TypedDict):
    meta: Meta
    data: HeadToHead


class DogPaceResponse(TypedDict):
    meta: Meta
    data: DogPace


class DogStatsResponse(TypedDict):
    meta: Meta
    data: DogStats


class TrainerListResponse(TypedDict):
    meta: Meta
    data: List[Trainer]


class TrainerResponse(TypedDict):
    meta: Meta
    data: Trainer


class TrainerEntryListResponse(TypedDict):
    meta: Meta
    data: List[TrainerEntry]


class TrainerRunListResponse(TypedDict):
    meta: Meta
    data: List[TrainerRun]


class TrainerStatsResponse(TypedDict):
    meta: Meta
    data: TrainerStats


class OwnerListResponse(TypedDict):
    meta: Meta
    data: List[Owner]


class OwnerResponse(TypedDict):
    meta: Meta
    data: Owner


class OwnerStatsResponse(TypedDict):
    meta: Meta
    data: OwnerStats


class TrackListResponse(TypedDict):
    meta: Meta
    data: List[Track]


class TrackResponse(TypedDict):
    meta: Meta
    data: Track


class TrackStatsResponse(TypedDict):
    meta: Meta
    data: TrackStats


class ParentListResponse(TypedDict):
    meta: Meta
    data: List[Parent]


class ParentStatsResponse(TypedDict):
    meta: Meta
    data: ParentStats


class ProgenyListResponse(TypedDict):
    meta: Meta
    data: List[Progeny]


class StatusResponse(TypedDict):
    meta: Meta
    data: Status


class CoverageResponse(TypedDict):
    meta: Meta
    data: Coverage


class UsageResponse(TypedDict):
    meta: Meta
    data: Usage


class ArchiveResponse(TypedDict):
    meta: Meta
    data: Archive


class ReferenceResponse(TypedDict):
    meta: Meta
    data: Reference


__all__ = [
    "Meta",
    "TrackRef",
    "LocalTime",
    "Off",
    "Freshness",
    "BeforeRace",
    "Weather",
    "TrainerRef",
    "OwnerRef",
    "LastRace",
    "Weight",
    "StartingPrice",
    "Margin",
    "Runner",
    "Betfair",
    "ResultRunner",
    "Received",
    "RaceResult",
    "Race",
    "RaceWeather",
    "InRunning",
    "Comment",
    "RaceCommentsRunner",
    "RaceComments",
    "WriteupRunner",
    "Writeup",
    "RaceWriteupDetail",
    "RaceWriteupRunner",
    "RaceWriteup",
    "CommentsVocabularyInRunning",
    "PreRace",
    "CommentsVocabulary",
    "Result",
    "RaceStatus",
    "BucketDog",
    "Pace",
    "AllDog",
    "Bucket",
    "Scope",
    "DogLayoff",
    "Filter",
    "Run",
    "Trend",
    "DogTrend",
    "Matching",
    "DiffersOn",
    "PrecedentResult",
    "Precedent",
    "RacePrecedents",
    "Field",
    "RaceFieldRunnerPace",
    "Here",
    "FromThisTrap",
    "AtThisGrade",
    "Layoff",
    "RaceFieldRunner",
    "Thin",
    "RaceField",
    "Trap",
    "TrapBias",
    "WinningTime",
    "ConditionField",
    "Condition",
    "QuickestAway",
    "SlowestAway",
    "WithoutData",
    "RaceAnalysisPaceScope",
    "RaceAnalysisPace",
    "RaceAnalysisRunnerPace",
    "RaceAnalysisRunner",
    "RaceAnalysis",
    "EarlyPace",
    "RacePaceField",
    "RacePaceScope",
    "MapRunner",
    "Map",
    "RacePace",
    "RaceConditionsField",
    "RaceConditions",
    "Form",
    "RaceFormRunner",
    "RaceForm",
    "RaceMarketRunner",
    "RaceMarket",
    "BreakdownRow",
    "MeetingRace",
    "Meeting",
    "CalendarDay",
    "TrackSpeed",
    "Fastest",
    "Summary",
    "TrapWins",
    "MeetingAnalysisRace",
    "MeetingAnalysis",
    "ByGrade",
    "Career",
    "Dog",
    "DogRun",
    "DogTrial",
    "DogEntry",
    "DogPrice",
    "HeadToHeadDogCareer",
    "HeadToHeadDog",
    "HeadToHeadRace",
    "HeadToHead",
    "DogPaceDog",
    "DogPacePace",
    "ByTrip",
    "MinimumRun",
    "Method",
    "DogPace",
    "Overall",
    "ByDistance",
    "ByTrap",
    "ByTrack",
    "DogStatsByGrade",
    "ByGoing",
    "ByTrainer",
    "DogStatsFilter",
    "Missing",
    "DogStats",
    "TrainerFiguresByTrack",
    "TrainerFigures",
    "Trainer",
    "TrainerEntry",
    "TrainerRun",
    "TrainerStatsByGrade",
    "TrainerStats",
    "OwnerDog",
    "Owner",
    "OwnerStatsByTrainer",
    "OwnerStatsByGrade",
    "OwnerStats",
    "Coordinates",
    "Track",
    "TrapStat",
    "Record",
    "TrackStats",
    "Parent",
    "ParentStatsOverall",
    "ByRegion",
    "ParentStatsByDistance",
    "ParentStatsByTrap",
    "ByAge",
    "ParentStatsByTrack",
    "TopOffspring",
    "ParentStatsMissing",
    "ParentStats",
    "ProgenyCareer",
    "Progeny",
    "Delay24h",
    "Region",
    "Status",
    "NotCarried",
    "CoverageRegion",
    "CoverageTrack",
    "Coverage",
    "Minute",
    "Today",
    "Month",
    "Usage",
    "ComputedUtc",
    "Entitie",
    "TotalCoverage",
    "Total",
    "ArchiveTrackCoverage",
    "Distance",
    "ArchiveTrack",
    "Archive",
    "ReferenceRegion",
    "Reference",
    "DogName",
    "ChangedPosition",
    "RaceChange",
    "NextTimeOut",
    "NextRunsComparedWith",
    "NextRun",
    "NextRunsRunner",
    "RaceNextRuns",
    "PriceReading",
    "MarketHistoryRunner",
    "RaceMarketHistory",
    "CurrentMarketRunner",
    "CurrentMarket",
    "TrapHistoryPeriod",
    "TrapHistoryFigures",
    "TrapHistoryTrap",
    "TrapHistoryMonthTrap",
    "TrapHistoryMonth",
    "TrapHistory",
    "AnyChange",
    "EventRunner",
    "Event",
    "Correction",
    "LeaderboardRow",
    "DogMatch",
    "DogIdentity",
    "StandardTime",
    "FastestRun",
    "WeatherBand",
    "WeatherEffect",
    "WhyEmpty",
    "FieldCompleteness",
    "FAQAnswer",
    "PriceAt",
    "DeclaredRunner",
    "StatsPeriod",
    "ArchiveField",
    "RaceListResponse",
    "RaceResponse",
    "RunnerListResponse",
    "RaceWeatherResponse",
    "RaceCommentsResponse",
    "RaceWriteupDetailResponse",
    "RaceWriteupListResponse",
    "CommentsVocabularyResponse",
    "RaceStatusResponse",
    "DogLayoffResponse",
    "DogTrendResponse",
    "RacePrecedentsResponse",
    "RaceFieldResponse",
    "RaceAnalysisResponse",
    "RacePaceResponse",
    "RaceConditionsResponse",
    "RaceFormResponse",
    "RaceMarketResponse",
    "RaceChangeListResponse",
    "RaceNextRunsResponse",
    "RaceMarketHistoryResponse",
    "CurrentMarketListResponse",
    "TrapHistoryResponse",
    "AnyChangeListResponse",
    "EventListResponse",
    "CorrectionListResponse",
    "LeaderboardRowListResponse",
    "DogIdentityResponse",
    "StandardTimeListResponse",
    "FastestRunListResponse",
    "WeatherEffectResponse",
    "FieldCompletenessListResponse",
    "FAQAnswerListResponse",
    "FAQAnswerResponse",
    "BreakdownRowListResponse",
    "MeetingListResponse",
    "CalendarDayListResponse",
    "MeetingAnalysisResponse",
    "MeetingResponse",
    "DogListResponse",
    "DogResponse",
    "DogRunListResponse",
    "DogTrialListResponse",
    "DogEntryListResponse",
    "DogPriceListResponse",
    "HeadToHeadResponse",
    "DogPaceResponse",
    "DogStatsResponse",
    "TrainerListResponse",
    "TrainerResponse",
    "TrainerEntryListResponse",
    "TrainerRunListResponse",
    "TrainerStatsResponse",
    "OwnerListResponse",
    "OwnerResponse",
    "OwnerStatsResponse",
    "TrackListResponse",
    "TrackResponse",
    "TrackStatsResponse",
    "ParentListResponse",
    "ParentStatsResponse",
    "ProgenyListResponse",
    "StatusResponse",
    "CoverageResponse",
    "UsageResponse",
    "ArchiveResponse",
    "ReferenceResponse",
]
