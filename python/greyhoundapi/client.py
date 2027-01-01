"""The client. The endpoint methods are generated from the same endpoint list as the documentation."""
from __future__ import annotations

import datetime as _dt
import http.client
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable, Dict, Iterator, Literal, Mapping, NamedTuple, Optional, Sequence, Union, cast

from . import types as t

__version__ = "2.2.0"

DEFAULT_BASE_URL = "https://api.greyhoundapi.com/v1"

Region = Literal["GB", "AU", "IE"]
DateLike = Union[str, _dt.date]
DateTimeLike = Union[str, _dt.datetime]
IdsLike = Union[str, int, Sequence[Union[int, str]]]


class RateLimit(NamedTuple):
    """The per-minute allowance, as the last answer gave it."""

    limit: Optional[int]
    remaining: Optional[int]
    reset: Optional[str]


class GreyhoundAPIError(Exception):
    """Any answer that is not a success, or a request that never got one.

    ``code`` is the API's own error code (``unauthorized``, ``not_found``, ``rate_limited``,
    ``quota_exceeded``, ...), or ``network_error`` when nothing answered.
    """

    def __init__(
        self,
        message: str,
        status: Optional[int] = None,
        code: Optional[str] = None,
        request_id: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.request_id = request_id
        self.details: Dict[str, Any] = details or {}


def _enc(value: Any) -> str:
    return urllib.parse.quote(str(value), safe="")


def _param(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, _dt.datetime):
        if value.tzinfo is not None:
            value = value.astimezone(_dt.timezone.utc).replace(tzinfo=None)
        return str(value.isoformat(timespec="seconds")) + "Z"
    if isinstance(value, _dt.date):
        return str(value.isoformat())
    if isinstance(value, (list, tuple, set, frozenset)):
        return "-".join(str(x) for x in value)
    return str(value)


def _int(value: Optional[str]) -> Optional[int]:
    try:
        return int(value) if value is not None else None
    except ValueError:
        return None


class GreyhoundAPI:
    """Client for the GreyhoundAPI.

    Args:
        api_key: Your API key.
        base_url: Override the API's address.
        timeout: Seconds to wait for an answer.
        max_retries: How many times to try again after a dropped connection, a 5xx answer or
            the per-minute limit. A used-up daily or monthly quota is never retried.
        max_wait: The longest pause, in seconds, before any one retry. If the API asks for
            longer, the error is raised instead.

    ``rate_limit`` holds the allowance as the last answer gave it.
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 30.0,
        max_retries: int = 2,
        max_wait: float = 60.0,
    ) -> None:
        if not api_key:
            raise ValueError("GreyhoundAPI: api_key is required.")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max(0, max_retries)
        self.max_wait = max_wait
        self.rate_limit = RateLimit(None, None, None)

    def __repr__(self) -> str:
        return "GreyhoundAPI(api_key={!r}, base_url={!r})".format(self.api_key[:14] + "...", self.base_url)

    # ---- requests -------------------------------------------------------------

    def get(self, path: str, params: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
        """Call any path, for something this version has no method for: ``gapi.get("/races", {"region": "GB"})``."""
        url = self.base_url + "/" + path.lstrip("/")
        clean = {k: _param(v) for k, v in (params or {}).items() if v is not None and v != ""}
        if clean:
            url += "?" + urllib.parse.urlencode(clean)
        attempt = 0
        while True:
            try:
                return self._once(url)
            except GreyhoundAPIError as err:
                pause = self._pause(err, attempt)
                if pause is None:
                    raise
            time.sleep(pause)
            attempt += 1

    def _pause(self, err: GreyhoundAPIError, attempt: int) -> Optional[float]:
        if attempt >= self.max_retries:
            return None
        if err.status == 429:
            if err.code == "quota_exceeded":
                return None
            asked = err.details.get("retry_after")
            pause = float(asked) if isinstance(asked, (int, float)) else 60.0 - time.time() % 60.0 + 0.5
        elif err.code == "network_error" or (err.status is not None and err.status >= 500):
            pause = 0.5 * 2.0**attempt
        else:
            return None
        return pause if pause <= self.max_wait else None

    def _note(self, headers: Any) -> None:
        if headers is not None and headers.get("X-RateLimit-Limit") is not None:
            self.rate_limit = RateLimit(
                _int(headers.get("X-RateLimit-Limit")), _int(headers.get("X-RateLimit-Remaining")), headers.get("X-RateLimit-Reset")
            )

    def _once(self, url: str) -> Dict[str, Any]:
        req = urllib.request.Request(url, method="GET")
        req.add_header("X-API-Key", self.api_key)
        req.add_header("Accept", "application/json")
        req.add_header("User-Agent", "greyhoundapi-python/" + __version__)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                self._note(resp.headers)
                raw = resp.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            self._note(exc.headers)
            raise self._error(exc) from None
        except (urllib.error.URLError, OSError, http.client.HTTPException) as exc:
            raise GreyhoundAPIError("Request failed: {}".format(getattr(exc, "reason", exc)), code="network_error") from None
        try:
            body = json.loads(raw)
        except ValueError:
            body = None
        if not isinstance(body, dict):
            raise GreyhoundAPIError("The answer was not JSON: " + " ".join(raw.split())[:200], code="bad_response")
        return body

    @staticmethod
    def _error(exc: urllib.error.HTTPError) -> GreyhoundAPIError:
        raw = exc.read().decode("utf-8", "replace")
        try:
            body = json.loads(raw)
        except ValueError:
            body = {}
        err = body.get("error") if isinstance(body, dict) else None
        meta = body.get("meta") if isinstance(body, dict) else None
        details: Dict[str, Any] = dict(err) if isinstance(err, dict) else {}
        after = _int(exc.headers.get("Retry-After")) if exc.headers is not None else None
        if after is not None:
            details["retry_after"] = after
        message = details.get("message")
        if not message:
            snippet = " ".join(raw.split())[:200]
            message = "HTTP {}{}".format(exc.code, ": " + snippet if snippet else "")
        return GreyhoundAPIError(
            str(message),
            status=exc.code,
            code=details.get("code"),
            request_id=(meta.get("request_id") if isinstance(meta, dict) else None) or (exc.headers.get("X-Request-Id") if exc.headers is not None else None),
            details=details,
        )

    # ---- paging ---------------------------------------------------------------

    def paginate(self, method: Union[str, Callable[..., Any]], *args: Any, **params: Any) -> Iterator[Any]:
        """Every item of a list, fetching the next page only when it is needed.

            for race in gapi.paginate(gapi.races, region="GB", date_from="2026-12-01"):
                ...

        ``method`` is one of this client's list methods, or a path such as ``"/races"``. Each page is one request.
        """
        cursor = params.pop("cursor", None)
        while True:
            if callable(method):
                page = method(*args, **(dict(params, cursor=cursor) if cursor else params))
            else:
                page = self.get(method, dict(params, cursor=cursor))
            data = page.get("data")
            if not isinstance(data, list):
                raise TypeError("paginate needs a list endpoint")
            yield from data
            following = (page.get("meta") or {}).get("next_cursor")
            if not following or following == cursor:
                return
            cursor = following

    # ---- racecards ---------------------------------------------------------
    def racecards_today(
        self,
        *,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        grade: Optional[str] = None,
        distance_m: Optional[int] = None,
        summary: Optional[bool] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """Every greyhound racecard scheduled today in Great Britain and Australia, resolved per track-
        local calendar day, with runners, traps, grades and start times.

        ``GET /racecards/today``

        Args:
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            grade: Filter by composed grade, e.g. A2, S1, D3, OR.
            distance_m: Filter by race distance in metres.
            summary: Race name, scheduled time, grade, distance, track and field size, and nothing
                else. No runners, no finishing positions, no freshness block. Defaults to false,
                which returns the full card. A day of GB, AU and IE racing is well over a thousand
                runners and their results; a summary row is about a fifth of the size, which is what
                you want when you are listing what is on rather than reading a field.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/racecards/today", {"region": region, "track_id": track_id, "grade": grade, "distance_m": distance_m, "summary": summary, "cursor": cursor, "limit": limit, "page": page}))

    def racecards_upcoming(
        self,
        *,
        hours: Optional[int] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        dog_id: Optional[IdsLike] = None,
        trainer_id: Optional[int] = None,
        grade: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """A rolling window of the next greyhound races to jump across GB, AU and IE, from the next
        hour up to the next 48, ordered by scheduled start time.

        ``GET /racecards/upcoming``

        Args:
            hours: Window size in hours, 1–48. Defaults to 8, or 48 when dog_id or trainer_id is sent.
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            dog_id: Only cards these dogs are on: one id, or up to 50. Withdrawn dogs do not count.
            trainer_id: Only cards this trainer has a runner on.
            grade: Filter by composed grade, e.g. A2, S1, D3, OR.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/racecards/upcoming", {"hours": hours, "region": region, "track_id": track_id, "dog_id": dog_id, "trainer_id": trainer_id, "grade": grade, "cursor": cursor, "limit": limit, "page": page}))


    # ---- races -------------------------------------------------------------
    def races(
        self,
        *,
        ids: Optional[IdsLike] = None,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        grade: Optional[str] = None,
        distance_m: Optional[int] = None,
        is_handicap: Optional[bool] = None,
        status: Optional[str] = None,
        updated_since: Optional[DateTimeLike] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """Search the full greyhound race archive by date range, region, track, grade, distance,
        handicap flag and lifecycle status, with cursor pagination.

        ``GET /races``

        Args:
            ids: Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g.
                ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one
                call against your rate limit. If any id has no record the whole request is refused
                with 400 invalid_id naming it, rather than quietly returning the rest.
            date_from: Start of the date range, track-local calendar date (YYYY-MM-DD).
            date_to: End of the date range, track-local calendar date, inclusive.
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            grade: Filter by composed grade, e.g. A2, S1, D3, OR.
            distance_m: Filter by race distance in metres.
            is_handicap: Restrict to handicap or non-handicap races.
            status: Lifecycle filter: scheduled, off, results_pending, complete, void, abandoned.
            updated_since: Only races whose card, runners or result changed after this UTC time, oldest
                change first. Follow meta.next_cursor. Not with page.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/races", {"ids": ids, "date_from": date_from, "date_to": date_to, "region": region, "track_id": track_id, "grade": grade, "distance_m": distance_m, "is_handicap": is_handicap, "status": status, "updated_since": updated_since, "cursor": cursor, "limit": limit, "page": page}))

    def race(self, race_id: int) -> t.RaceResponse:
        """Full detail for one greyhound race: track, grade, distance, going, scheduled and official
        off-times, lifecycle status, freshness metadata and the complete runner line-up.

        ``GET /races/{race_id}``
        """
        return cast(t.RaceResponse, self.get("/races/{race_id}".format(race_id=_enc(race_id))))

    def race_runners(self, race_id: int) -> t.RunnerListResponse:
        """Just the runners for one race: trap draws, dogs, breeding, trainers, owners, weights, and
        positions, times and prices once the result is in.

        ``GET /races/{race_id}/runners``
        """
        return cast(t.RunnerListResponse, self.get("/races/{race_id}/runners".format(race_id=_enc(race_id))))


    # ---- weather -----------------------------------------------------------
    def race_weather(self, race_id: int) -> t.RaceWeatherResponse:
        """Temperature, wind, gusts and rain at the track for the hour the race went off, with the rain
        and wind in the hours before it.

        ``GET /races/{race_id}/weather``
        """
        return cast(t.RaceWeatherResponse, self.get("/races/{race_id}/weather".format(race_id=_enc(race_id))))


    # ---- comments ----------------------------------------------------------
    def race_comments(self, race_id: int) -> t.RaceCommentsResponse:
        """How each runner ran, as structured events and a one-line summary, or for Australian racing
        the view before the off.

        Live Plus plan.

        ``GET /races/{race_id}/comments``
        """
        return cast(t.RaceCommentsResponse, self.get("/races/{race_id}/comments".format(race_id=_enc(race_id))))

    def race_writeup(self, race_id: int) -> t.RaceWriteupDetailResponse:
        """A written preview and report for one race, with a line on every runner, written from the
        records.

        Live Plus plan.

        ``GET /races/{race_id}/writeup``
        """
        return cast(t.RaceWriteupDetailResponse, self.get("/races/{race_id}/writeup".format(race_id=_enc(race_id))))

    def writeups_upcoming(
        self,
        *,
        hours: Optional[int] = None,
        region: Optional[Region] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.RaceWriteupListResponse:
        """Previews for the races about to run, written from the field and its form before the off,
        over the next 1 to 48 hours.

        Live Plus plan.

        ``GET /writeups/upcoming``

        Args:
            hours: Window size in hours, 1 to 48. Defaults to 24.
            region: Filter by region code: GB, AU or IE.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.RaceWriteupListResponse, self.get("/writeups/upcoming", {"hours": hours, "region": region, "cursor": cursor, "limit": limit}))

    def writeups_results(
        self,
        *,
        hours: Optional[int] = None,
        date: Optional[DateLike] = None,
        region: Optional[Region] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.RaceWriteupListResponse:
        """Full write-ups for races already run, with the preview, the report and a line on every
        runner, over the last hours or for one date.

        Live Plus plan.

        ``GET /writeups/results``

        Args:
            hours: Window size in hours, 1 to 168. Defaults to 24. Not with date.
            date: Every race run on this date (YYYY-MM-DD), instead of a window of hours.
            region: Filter by region code: GB, AU or IE.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.RaceWriteupListResponse, self.get("/writeups/results", {"hours": hours, "date": date, "region": region, "cursor": cursor, "limit": limit}))

    def comments_vocabulary(self) -> t.CommentsVocabularyResponse:
        """Every event, place, verdict and trait the comments endpoint can return, with its wording.

        Live Plus plan.

        ``GET /comments/vocabulary``
        """
        return cast(t.CommentsVocabularyResponse, self.get("/comments/vocabulary"))


    # ---- races -------------------------------------------------------------
    def race_result(self, race_id: int) -> t.RaceResponse:
        """The result view of a race: finishing order, starting prices, sectionals, run times, beaten
        distances, dividends and the exact off and receipt times.

        ``GET /races/{race_id}/result``
        """
        return cast(t.RaceResponse, self.get("/races/{race_id}/result".format(race_id=_enc(race_id))))

    def race_status(self, race_id: int) -> t.RaceStatusResponse:
        """The lifecycle and freshness record of a race: current status, official off delay, when
        results arrived and how far behind the scheduled start they were.

        ``GET /races/{race_id}/status``
        """
        return cast(t.RaceStatusResponse, self.get("/races/{race_id}/status".format(race_id=_enc(race_id))))

    def race_changes(self, race_id: int, *, since: Optional[DateTimeLike] = None) -> t.RaceChangeListResponse:
        """Every change to a race's card or its result, oldest first: withdrawals, reserves, new
        runners, changed traps, redrawn cards and corrected results. They stay readable after the race.

        ``GET /races/{race_id}/changes``

        Args:
            since: Only changes seen after this UTC time. Use at of the last change you have.
        """
        return cast(t.RaceChangeListResponse, self.get("/races/{race_id}/changes".format(race_id=_enc(race_id)), {"since": since}))

    def race_next_runs(self, race_id: int, *, as_of: Optional[DateTimeLike] = None) -> t.RaceNextRunsResponse:
        """How the finishers of one race have run since: the next three runs of each, how many won next
        time out, and how that compares with what is usual for the grade.

        ``GET /races/{race_id}/next-runs``

        Args:
            as_of: Count only runs that went off before this UTC time, in the runs and in the
                comparison. Must be later than the race. Defaults to now.
        """
        return cast(t.RaceNextRunsResponse, self.get("/races/{race_id}/next-runs".format(race_id=_enc(race_id)), {"as_of": as_of}))


    # ---- dogs --------------------------------------------------------------
    def dog_layoff(self, dog_id: int) -> t.DogLayoffResponse:
        """How a greyhound has run after different lengths of time off, shown beside how greyhounds
        generally run after the same break, because most dogs race weekly and have very few runs
        after a long one.

        Live Plus plan.

        ``GET /dogs/{dog_id}/layoff``
        """
        return cast(t.DogLayoffResponse, self.get("/dogs/{dog_id}/layoff".format(dog_id=_enc(dog_id))))

    def dog_trend(
        self,
        dog_id: int,
        *,
        track_id: Optional[int] = None,
        distance_m: Optional[int] = None,
        window: Optional[int] = None,
    ) -> t.DogTrendResponse:
        """Whether a greyhound is running quicker or slower over its recent races, each run measured
        against par for that track and distance, and the change reported beside the dog's own run-
        to-run variation so you can tell a trend from noise.

        Live Plus plan.

        ``GET /dogs/{dog_id}/trend``

        Args:
            track_id: Only runs at this track.
            distance_m: Only runs over this distance.
            window: How many recent runs to read, 4 to 40. Defaults to 12.
        """
        return cast(t.DogTrendResponse, self.get("/dogs/{dog_id}/trend".format(dog_id=_enc(dog_id)), {"track_id": track_id, "distance_m": distance_m, "window": window}))


    # ---- races -------------------------------------------------------------
    def race_precedents(self, race_id: int, *, limit: Optional[int] = None) -> t.RacePrecedentsResponse:
        """Races from the archive that ran under matching conditions at this track and distance, with
        what actually happened in them, and an explicit list of what each one matched on and where
        it differs.

        Live Plus plan.

        ``GET /races/{race_id}/precedents``

        Args:
            limit: How many precedents to return, 1 to 50. Defaults to 20.
        """
        return cast(t.RacePrecedentsResponse, self.get("/races/{race_id}/precedents".format(race_id=_enc(race_id)), {"limit": limit}))

    def race_field(
        self,
        race_id: int,
        *,
        as_of: Optional[DateTimeLike] = None,
    ) -> t.RaceFieldResponse:
        """The whole field in one call: record here, grade record, layoff and the draw, per runner.

        Live Plus plan.

        ``GET /races/{race_id}/field``

        Args:
            as_of: Count only runs before this UTC time. Defaults to the start of the race, and cannot
                be later than it.
        """
        return cast(t.RaceFieldResponse, self.get("/races/{race_id}/field".format(race_id=_enc(race_id)), {"as_of": as_of}))

    def race_analysis(self, race_id: int) -> t.RaceAnalysisResponse:
        """Conditions and measured early pace for one race in a single request, joined per runner, the
        trap record at this track and distance, typical winning times, field experience, and each
        runner's early split with the sample behind it.

        Live Plus plan.

        ``GET /races/{race_id}/analysis``
        """
        return cast(t.RaceAnalysisResponse, self.get("/races/{race_id}/analysis".format(race_id=_enc(race_id))))

    def race_pace(self, race_id: int) -> t.RacePaceResponse:
        """Each runner's measured early split from past runs at this track over this exact distance,
        with the number of runs behind every figure and the runners we have no data for named rather
        than omitted.

        Live Plus plan.

        ``GET /races/{race_id}/pace``
        """
        return cast(t.RacePaceResponse, self.get("/races/{race_id}/pace".format(race_id=_enc(race_id))))

    def race_conditions(self, race_id: int) -> t.RaceConditionsResponse:
        """The context one race runs in: how each trap has performed at this track over this exact
        distance, what a winning time looks like here, and how experienced the field is, every
        figure with the sample it is drawn from.

        Live Plus plan.

        ``GET /races/{race_id}/conditions``
        """
        return cast(t.RaceConditionsResponse, self.get("/races/{race_id}/conditions".format(race_id=_enc(race_id))))

    def race_form(self, race_id: int, *, runs: Optional[int] = None) -> t.RaceFormResponse:
        """The full race card with every runner's recent form attached, the race and its dogs' form
        lines in a single call instead of one request per runner.

        Live Plus plan.

        ``GET /races/{race_id}/form``

        Args:
            runs: Form lines per runner, most recent first. Default 6, maximum 12.
        """
        return cast(t.RaceFormResponse, self.get("/races/{race_id}/form".format(race_id=_enc(race_id)), {"runs": runs}))

    def race_market(self, race_id: int) -> t.RaceMarketResponse:
        """Factual market data for a race: each runner's starting price plus the best exchange back and
        lay prices captured seconds before the off, with the exchange selection id and the time they
        were taken.

        ``GET /races/{race_id}/market``
        """
        return cast(t.RaceMarketResponse, self.get("/races/{race_id}/market".format(race_id=_enc(race_id))))

    def race_market_history(
        self,
        race_id: int,
        *,
        seconds_before_off: Optional[int] = None,
        dog_id: Optional[int] = None,
        from_: Optional[DateTimeLike] = None,
        to: Optional[DateTimeLike] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.RaceMarketHistoryResponse:
        """Each runner's back and lay price through the last three minutes before the off, in time
        order, each with how many seconds before the off it was read.

        ``GET /races/{race_id}/market/history``

        Args:
            seconds_before_off: Only the last price at or before this many seconds before the off, 0 to
                3600. Not with from, to or cursor.
            dog_id: Only this dog.
            from_: Readings at or after this UTC time.
            to: Readings at or before this UTC time.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Readings per page, 1 to 50. Every runner is read at the same moment, so 50 means up
                to 50 prices per dog.
        """
        return cast(t.RaceMarketHistoryResponse, self.get("/races/{race_id}/market/history".format(race_id=_enc(race_id)), {"seconds_before_off": seconds_before_off, "dog_id": dog_id, "from": from_, "to": to, "cursor": cursor, "limit": limit}))

    def markets(
        self,
        *,
        minutes_to_off: Optional[int] = None,
        ids: Optional[IdsLike] = None,
        region: Optional[Region] = None,
        changed_since: Optional[DateTimeLike] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.CurrentMarketListResponse:
        """The current back and lay price of every runner in the races about to start, soonest first.
        Withdrawn dogs are left out, and prices are null before the market opens.

        ``GET /markets``

        Args:
            minutes_to_off: Races that start within this many minutes, 1 to 60. Defaults to 5 when no
                ids are sent.
            ids: Races to read, up to 50 ids, dash or comma separated. Each id costs one call against
                your rate limit. If any id has no record the whole request is refused with 400
                invalid_id.
            region: Filter by region code: GB, AU or IE.
            changed_since: Only races with a newer price than this UTC time. Send meta.last_update of
                your last answer. The last ten seconds are read again, so a race can repeat.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.CurrentMarketListResponse, self.get("/markets", {"minutes_to_off": minutes_to_off, "ids": ids, "region": region, "changed_since": changed_since, "cursor": cursor, "limit": limit}))

    def changes(
        self,
        *,
        since: Optional[DateTimeLike] = None,
        type: Optional[str] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        dog_id: Optional[int] = None,
        trainer_id: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.AnyChangeListResponse:
        """What changed on any race, in one list, oldest first: dogs withdrawn, reserves given a run,
        new traps, new start times and corrected results, each with its race, track and start time.

        ``GET /changes``

        Args:
            since: Only changes after this UTC time. Leave it out for the last 24 hours. To go on from
                your last call, send the meta.complete_to it gave.
            type: Only these kinds of change, one or several, comma separated: start_time_changed,
                runner_withdrawn, reserve_promoted, runner_added, trap_changed, runner_reinstated,
                card_redrawn or result_updated.
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            dog_id: Only changes that touch this dog: those that name it, also as the dog that was
                replaced or came in, and a new start time, a redrawn card or a corrected result of a
                race it is in.
            trainer_id: The same for every dog of one trainer.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.AnyChangeListResponse, self.get("/changes", {"since": since, "type": type, "region": region, "track_id": track_id, "dog_id": dog_id, "trainer_id": trainer_id, "cursor": cursor, "limit": limit}))

    def events(
        self,
        *,
        since: Optional[DateTimeLike] = None,
        event: Optional[str] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        race_id: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.EventListResponse:
        """Every status change, result and card change that was sent on the stream and to webhooks in
        the last 30 days, oldest first, each with its event id, so a server that was down can read what
        it missed.

        ``GET /events``

        Args:
            since: Only events sent since this UTC time, such as the time your server went down. Leave
                it out for all that are kept.
            event: Only these events, one or several, comma separated: race.status_changed,
                result.received, result.updated or card.updated.
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            race_id: Only events on this race.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.EventListResponse, self.get("/events", {"since": since, "event": event, "region": region, "track_id": track_id, "race_id": race_id, "cursor": cursor, "limit": limit}))

    def corrections(
        self,
        *,
        since: Optional[DateTimeLike] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        type: Optional[Literal["race_corrected", "runner_corrected", "price_corrected", "dog_joined", "dog_renamed", "race_removed"]] = None,
        field: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.CorrectionListResponse:
        """Which past races, prices and dog ids have been corrected since a time you give, such as your
        last import: the race or dog, the fields that changed, when and why, oldest first.

        ``GET /corrections``

        Args:
            since: Only corrections made since this UTC time. Use the time you started your last import
                or your last call. Leave it out for all that are kept.
            region: Only races in this country, and dogs that have run there: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            type: Only one kind: race_corrected, runner_corrected, price_corrected, dog_joined,
                dog_renamed or race_removed.
            field: Only corrections to one field, under its name in changed_fields, such as sp,
                run_time_s, distance_m, trainer or dog_id. A name it does not know gets the full list
                back.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.CorrectionListResponse, self.get("/corrections", {"since": since, "region": region, "track_id": track_id, "type": type, "field": field, "cursor": cursor, "limit": limit}))


    # ---- results -----------------------------------------------------------
    def results_today(
        self,
        *,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """Every greyhound race completed today across GB, AU and IE, most recent first, with finishing
        order, prices, times and dividends.

        ``GET /results/today``

        Args:
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/results/today", {"region": region, "track_id": track_id, "cursor": cursor, "limit": limit, "page": page}))

    def results_yesterday(
        self,
        *,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """Every greyhound race completed yesterday across GB, AU and IE, most recent first, with
        finishing order, prices, times and dividends.

        ``GET /results/yesterday``

        Args:
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/results/yesterday", {"region": region, "track_id": track_id, "cursor": cursor, "limit": limit, "page": page}))

    def results(
        self,
        *,
        ids: Optional[IdsLike] = None,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        grade: Optional[str] = None,
        distance_m: Optional[int] = None,
        dog_id: Optional[int] = None,
        trainer_id: Optional[int] = None,
        owner_id: Optional[int] = None,
        winner_trap: Optional[int] = None,
        winner_sp_min: Optional[float] = None,
        winner_sp_max: Optional[float] = None,
        going: Optional[Literal["fast", "slightly_fast", "standard", "slightly_slow", "slow"]] = None,
        winner_comment: Optional[str] = None,
        comment_place: Optional[str] = None,
        is_handicap: Optional[bool] = None,
        include: Optional[str] = None,
        sort: Optional[Literal["scheduled_start", "winner_sp"]] = None,
        order: Optional[Literal["desc", "asc"]] = None,
        price_at_seconds_before_off: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """Search historical greyhound results across the whole archive by date range, region, track,
        grade, distance, dog, trainer or owner.

        ``GET /results``

        Args:
            ids: Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g.
                ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one
                call against your rate limit. If any id has no record the whole request is refused
                with 400 invalid_id naming it, rather than quietly returning the rest.
            date_from: Start of the date range, track-local calendar date (YYYY-MM-DD).
            date_to: End of the date range, track-local calendar date, inclusive.
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            grade: Filter by composed grade, e.g. A2, S1, D3, OR.
            distance_m: Filter by race distance in metres.
            dog_id: Restrict to one dog's races.
            trainer_id: Restrict to one trainer's runners.
            owner_id: Restrict to one owner's runners.
            winner_trap: Only races won from this trap, 1 to 8. A dead heat counts if either winner
                ran from it.
            winner_sp_min: Only races whose winner started at this decimal price or longer, e.g. 4
                for 3/1 and bigger.
            winner_sp_max: Only races whose winner started at this decimal price or shorter, e.g. 2
                for evens or odds-on.
            going: The going, by band: fast (a going figure of +20 or higher), slightly_fast,
                standard (no allowance), slightly_slow or slow (-20 or lower). Great Britain only: no
                going is published for Australian or Irish races, so this filter finds none of them.
            winner_comment: Live Plus. Only races whose winner's comment carries this event, a name
                from the comment vocabulary: an in-running event for Great Britain and Ireland (e.g.
                slow_start, crowded, led_throughout), or a pre-race verdict or trait for Australia
                (e.g. strong_chance, early_speed). One call reads up to 4,000 races, so a page can
                hold fewer than limit while older races remain: follow meta.next_cursor until it is
                null. meta.comment_scan says how far each call read.
            comment_place: Live Plus. With an in-running winner_comment, only where it happened at
                this place, e.g. bend_1, run_in, back_straight.
            is_handicap: true for handicap races only, where the dogs start from different marks, or
                false to leave them out. We mark handicaps in British races only, so true finds none in
                Ireland or Australia.
            include: Send all_runners to get every declared dog with each race, not only the placed
                ones: result.all_runners lists the scratched, withdrawn and reserve dogs and those that
                did not finish as well, each with its runner_status. It works with every filter here and
                with cursor. limit still counts races, and a page is still one call.
            sort: What to put the races in order of: scheduled_start, the start time, which is used when
                you leave this out, or winner_sp, the starting price of the winner.
            order: desc for the latest race or the biggest price first, which is used when you leave
                this out, or asc for the oldest race or the shortest price first.
            price_at_seconds_before_off: Give every dog its price at this moment before the off, 0 to
                3600 seconds: 120 for two minutes out. Each then carries price_at, or null where no
                reading was kept. Send include=all_runners with it for every runner and not only the
                placed ones.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/results", {"ids": ids, "date_from": date_from, "date_to": date_to, "region": region, "track_id": track_id, "grade": grade, "distance_m": distance_m, "dog_id": dog_id, "trainer_id": trainer_id, "owner_id": owner_id, "winner_trap": winner_trap, "winner_sp_min": winner_sp_min, "winner_sp_max": winner_sp_max, "going": going, "winner_comment": winner_comment, "comment_place": comment_place, "is_handicap": is_handicap, "include": include, "sort": sort, "order": order, "price_at_seconds_before_off": price_at_seconds_before_off, "cursor": cursor, "limit": limit, "page": page}))

    def results_breakdown(
        self,
        by: Literal["trap", "price", "going", "favourite", "month", "track", "distance", "grade", "runners", "time_of_day", "layoff", "sex", "last_run", "runner_price", "month_of_year"],
        *,
        span: Optional[Literal["30", "365", "all"]] = None,
        month_from: Optional[str] = None,
        month_to: Optional[str] = None,
        with_months: Optional[bool] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        distance_m: Optional[int] = None,
        going: Optional[Literal["fast", "slightly_fast", "standard", "slightly_slow", "slow"]] = None,
        runners: Optional[int] = None,
        grade: Optional[str] = None,
        winner_trap: Optional[int] = None,
        winner_price: Optional[Literal["odds_on", "evens_to_2_1", "9_4_to_3_1", "7_2_to_6_1", "13_2_to_10_1", "over_10_1"]] = None,
        favourite: Optional[bool] = None,
        time_of_day: Optional[Literal["morning", "afternoon", "evening"]] = None,
        layoff: Optional[Literal["first_run", "up_to_7", "8_to_14", "15_to_28", "29_to_60", "over_60"]] = None,
        sex: Optional[Literal["dog", "bitch"]] = None,
        last_run: Optional[Literal["won", "beaten", "none"]] = None,
        runner_price: Optional[Literal["odds_on", "evens_to_2_1", "9_4_to_3_1", "7_2_to_6_1", "13_2_to_10_1", "over_10_1"]] = None,
    ) -> t.BreakdownRowListResponse:
        """Count every completed race one way, by winning trap, the winner's price, going, favourite,
        month, track, distance or grade, with the share each group holds.

        ``GET /results/breakdown``

        Args:
            by: How to group the races: trap (the winning trap), price (the winner's starting price,
                in six bands), going, favourite (won or beaten), month, track, distance, grade (the
                grade family) or runners (the field size). Four more count runners instead of races:
                time_of_day (morning, afternoon or evening on the track's clock), layoff (days since
                the dog's previous run), sex, last_run (won or beaten last time), runner_price (the
                runner's own starting price, in the six bands) and month_of_year (every January
                together, and so on); each row then gives ran, won, win_pct, the runners' fair share
                even_pct, and the return at starting price.
            span: 30 for the last 30 days, 365 for the last 12 months, all (the default) for every
                race on record.
            month_from: A custom range in place of span: the first month to count, YYYY-MM. Counts
                go by whole month. Not with by=track.
            month_to: The last month to count, YYYY-MM; this month when left out.
            with_months: true adds meta.months: the races in each month at this place (and grade),
                for drawing a date picker.
            region: GB, AU or IE. Needed unless a track_id is given, which sets the region itself.
            track_id: Filter to a single track. Track IDs come from List tracks.
            distance_m: Filter by race distance in metres.
            going: Count only races run in this going band.
            runners: Count only races with this many runners, 3 to 8; 3 counts races of three or
                fewer. meta.fields lists the field sizes the races cover.
            grade: Count only races in this grade family: the letters of the race grade, so A counts
                A1 to A12, OR open races, HP, D and S their grades in Britain; G, M or MX in
                Australia. meta.grades lists the families the races cover.
            winner_trap: Look for races won from this trap, 1 to 8: each row gains hits and hit_pct.
            winner_price: Look for races whose winner started in this price band.
            favourite: true to look for races the starting-price favourite won, false for races it
                lost. In a runner question, true counts only the runners that started favourite.
            time_of_day: Count only runners in races run at this time on the track's own clock:
                morning before 1pm, afternoon 1pm to 6pm, evening from 6pm. Makes it a runner
                question.
            layoff: Count only runners this many days after their previous run. Makes it a runner
                question.
            sex: Count only dogs or only bitches. Ireland records sex from 2026. Makes it a runner
                question.
            last_run: Count only runners that won, or were beaten, in their previous run (none: no
                run before on record). Makes it a runner question.
            runner_price: Count only runners that started at this price, whether they won or not:
                with it, the return answers what £1 on every such runner brought back. Makes it a
                runner question.
        """
        return cast(t.BreakdownRowListResponse, self.get("/results/breakdown", {"by": by, "span": span, "month_from": month_from, "month_to": month_to, "with_months": with_months, "region": region, "track_id": track_id, "distance_m": distance_m, "going": going, "runners": runners, "grade": grade, "winner_trap": winner_trap, "winner_price": winner_price, "favourite": favourite, "time_of_day": time_of_day, "layoff": layoff, "sex": sex, "last_run": last_run, "runner_price": runner_price}))

    def latest_results(
        self,
        *,
        since: Optional[DateTimeLike] = None,
        region: Optional[Region] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """Results ordered by the moment they reached the pipeline, the polling companion to the
        WebSocket stream, with a since cursor for gapless catch-up.

        ``GET /results/latest``

        Args:
            since: Return results received after this UTC instant. Use freshness.results_received of
                the newest result you have. More than one page may have arrived since then: follow
                meta.next_cursor.
            region: Filter by region code: GB, AU or IE.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/results/latest", {"since": since, "region": region, "cursor": cursor, "limit": limit, "page": page}))

    def leaderboards(
        self,
        *,
        entity: Optional[Literal["trainer", "owner", "dog"]] = None,
        sort: Optional[Literal["wins", "runs", "win_rate"]] = None,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        distance_m: Optional[int] = None,
        grade: Optional[str] = None,
        min_runs: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.LeaderboardRowListResponse:
        """Trainers, owners or dogs ranked by wins, runs or win rate over any period of up to a year, by
        country, track, distance or grade.

        ``GET /leaderboards``

        Args:
            entity: What to rank: trainer, which is used when you leave this out, owner or dog.
            sort: What to rank by, highest first. wins when you leave this out.
            date_from: The first day to count, by the date at the track. Leave out both dates for the
                last 30 days.
            date_to: The last day to count, itself included. Leave it out for up to the newest day there
                is. A period can be up to a year.
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            distance_m: Filter by race distance in metres.
            grade: Filter by composed grade, e.g. A2, S1, D3, OR.
            min_runs: List only those with at least this many runs. Without it, sort=win_rate asks for
                20 runs, or 10 for a dog, so that one lucky run does not lead the table.
            cursor: Pass meta.next_cursor back for the next page. The tables are built again each night.
                A cursor from before that carries on from the same place in the new tables, so a name
                can come twice or be missed: when meta.computed_utc changes between two pages, start
                again for an exact list.
            limit: How many to list, 1–50. Defaults to 50.
        """
        return cast(t.LeaderboardRowListResponse, self.get("/leaderboards", {"entity": entity, "sort": sort, "date_from": date_from, "date_to": date_to, "region": region, "track_id": track_id, "distance_m": distance_m, "grade": grade, "min_runs": min_runs, "cursor": cursor, "limit": limit}))


    # ---- meetings ----------------------------------------------------------
    def meetings(
        self,
        *,
        date: Optional[DateLike] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.MeetingListResponse:
        """Find greyhound meetings by track-local date, region and track, each with a summary of the
        races staged at the fixture.

        ``GET /meetings``

        Args:
            date: Track-local calendar date (YYYY-MM-DD).
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.MeetingListResponse, self.get("/meetings", {"date": date, "region": region, "track_id": track_id, "cursor": cursor, "limit": limit}))

    def meetings_today(
        self,
        *,
        region: Optional[Region] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.MeetingListResponse:
        """Today's greyhound fixtures across GB, AU and IE, each meeting with its full race list,
        resolved per track-local calendar day.

        ``GET /meetings/today``

        Args:
            region: Filter by region code: GB, AU or IE.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.MeetingListResponse, self.get("/meetings/today", {"region": region, "cursor": cursor, "limit": limit}))

    def meetings_calendar(
        self,
        *,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> t.CalendarDayListResponse:
        """Which tracks raced on which days: one row per track per day with the number of meetings and
        races on each. Coverage as data, in a single call instead of one per day.

        ``GET /meetings/calendar``

        Args:
            date_from: Start of the date range, track-local calendar date (YYYY-MM-DD).
            date_to: End of the date range, track-local calendar date, inclusive.
            region: Filter by region code: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.CalendarDayListResponse, self.get("/meetings/calendar", {"date_from": date_from, "date_to": date_to, "region": region, "track_id": track_id, "limit": limit}))

    def meeting_analysis(self, meeting_id: int) -> t.MeetingAnalysisResponse:
        """A whole card as one unit: how fast the track actually ran, measured against the average
        winning time for each distance, and whether the published going agreed with it.

        Live Plus plan.

        ``GET /meetings/{meeting_id}/analysis``
        """
        return cast(t.MeetingAnalysisResponse, self.get("/meetings/{meeting_id}/analysis".format(meeting_id=_enc(meeting_id))))

    def meeting(self, meeting_id: int) -> t.MeetingResponse:
        """One meeting in full: the track, the track-local date and every race staged at the fixture
        with grade, distance, start time and status.

        ``GET /meetings/{meeting_id}``
        """
        return cast(t.MeetingResponse, self.get("/meetings/{meeting_id}".format(meeting_id=_enc(meeting_id))))


    # ---- dogs --------------------------------------------------------------
    def search_dogs(
        self,
        *,
        ids: Optional[IdsLike] = None,
        name: Optional[str] = None,
        sire: Optional[str] = None,
        dam: Optional[str] = None,
        sex: Optional[str] = None,
        fuzzy: Optional[bool] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.DogListResponse:
        """Find greyhounds by name, sire, dam or sex, the entry point for dog IDs used across the form,
        entries, prices and head-to-head endpoints.

        ``GET /dogs/search``

        Args:
            ids: Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g.
                ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one
                call against your rate limit. If any id has no record the whole request is refused
                with 400 invalid_id naming it, rather than quietly returning the rest.
            name: Name to match. Prefix and close-match lookups both work.
            sire: Filter by sire name.
            dam: Filter by dam name.
            sex: d (dog) or b (bitch).
            fuzzy: Send true to find the name when it is spelt a little differently. Apostrophes, spaces
                and capitals make no difference, and small spelling mistakes are forgiven. The closest
                names come first, each with match_type and match_score.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.DogListResponse, self.get("/dogs/search", {"ids": ids, "name": name, "sire": sire, "dam": dam, "sex": sex, "fuzzy": fuzzy, "cursor": cursor, "limit": limit}))

    def dog(self, dog_id: int) -> t.DogResponse:
        """A greyhound's full profile: identity, colour, breeding, seasonality and career statistics
        including per-grade record and days since last run.

        ``GET /dogs/{dog_id}``
        """
        return cast(t.DogResponse, self.get("/dogs/{dog_id}".format(dog_id=_enc(dog_id))))

    def dog_form(
        self,
        dog_id: int,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.DogRunListResponse:
        """A greyhound's complete race-by-race history, newest first: track, grade, distance, trap,
        position, price, sectional, run time and weight.

        ``GET /dogs/{dog_id}/form``

        Args:
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.DogRunListResponse, self.get("/dogs/{dog_id}/form".format(dog_id=_enc(dog_id)), {"cursor": cursor, "limit": limit}))

    def dog_trials(
        self,
        dog_id: int,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.DogTrialListResponse:
        """A greyhound's trial runs, newest first: track, trial grade (T1 to T4), distance, going,
        trap, position, times and weight. Great Britain.

        ``GET /dogs/{dog_id}/trials``

        Args:
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.DogTrialListResponse, self.get("/dogs/{dog_id}/trials".format(dog_id=_enc(dog_id)), {"cursor": cursor, "limit": limit}))

    def dog_entries(self, dog_id: int) -> t.DogEntryListResponse:
        """A greyhound's declared upcoming runs: race, track, grade, distance, trap draw and track-
        local start time.

        ``GET /dogs/{dog_id}/entries``
        """
        return cast(t.DogEntryListResponse, self.get("/dogs/{dog_id}/entries".format(dog_id=_enc(dog_id))))

    def dog_prices(
        self,
        dog_id: int,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.DogPriceListResponse:
        """Every historical run for a greyhound with its starting price and the exchange back and lay
        prices taken just before the off, factual market data across the dog's whole career.

        ``GET /dogs/{dog_id}/prices``

        Args:
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.DogPriceListResponse, self.get("/dogs/{dog_id}/prices".format(dog_id=_enc(dog_id)), {"cursor": cursor, "limit": limit}))

    def dog_head_to_head(self, dog_id: int, rival_id: int) -> t.HeadToHeadResponse:
        """Compare two greyhounds directly: shared races, who finished ahead and how often, plus each
        dog's career record, the factual rivalry view.

        ``GET /dogs/{dog_id}/head-to-head/{rival_id}``
        """
        return cast(t.HeadToHeadResponse, self.get("/dogs/{dog_id}/head-to-head/{rival_id}".format(dog_id=_enc(dog_id), rival_id=_enc(rival_id))))

    def dog_pace(self, dog_id: int) -> t.DogPaceResponse:
        """How a greyhound RUNS a race rather than how fast: its average rank at the first bend, its
        average finish, and the gap between them. Positive means it passes runners, negative means
        it comes back to the field. Rebuilt nightly from every timed run.

        Live Plus plan.

        ``GET /dogs/{dog_id}/pace``
        """
        return cast(t.DogPaceResponse, self.get("/dogs/{dog_id}/pace".format(dog_id=_enc(dog_id))))

    def dog_stats(
        self,
        dog_id: int,
        *,
        track_id: Optional[int] = None,
        distance_m: Optional[int] = None,
        grade: Optional[str] = None,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        group_by: Optional[Literal["year", "month"]] = None,
        trap: Optional[int] = None,
        last_n: Optional[int] = None,
        events: Optional[str] = None,
    ) -> t.DogStatsResponse:
        """Career splits for one greyhound: strike rate by distance, trap, track, grade, going and
        trainer, with best and average winning times in each, what tends to happen, rather than what
        happened. Narrow every split to one track and distance with track_id and distance_m.

        Live Plus plan.

        ``GET /dogs/{dog_id}/stats``

        Args:
            track_id: Restrict every split to this track. Combine with distance_m to ask "at this
                track, over this trip".
            distance_m: Restrict every split to this distance.
            grade: Restrict every split to this grade.
            date_from: Restrict every split to runs from this day on, by the date at the track.
            date_to: Restrict every split to runs up to this day, itself included.
            group_by: Get the record period by period as well, in by_period: year or month. Without
                dates it covers the whole career.
            trap: Restrict every split to runs from this trap.
            last_n: Restrict every split to its newest runs, 1 to 500, that fit the other filters: 20
                for its last 20 runs. overall stays the whole career.
            events: Count the runs with any of these in-running events, each run once, in
                by_comment.in_running.any_of. Names come from the comment vocabulary, with a colon and a
                place to ask for one place. Up to 20, separated by commas.
        """
        return cast(t.DogStatsResponse, self.get("/dogs/{dog_id}/stats".format(dog_id=_enc(dog_id)), {"track_id": track_id, "distance_m": distance_m, "grade": grade, "date_from": date_from, "date_to": date_to, "group_by": group_by, "trap": trap, "last_n": last_n, "events": events}))

    def dog_identity(self, dog_id: int) -> t.DogIdentityResponse:
        """Whether one greyhound is held as two records, such as an Irish and a British one: the ids
        already joined to this dog, and other records that may be the same dog, with what matches and
        whether it is confirmed.

        ``GET /dogs/{dog_id}/identity``
        """
        return cast(t.DogIdentityResponse, self.get("/dogs/{dog_id}/identity".format(dog_id=_enc(dog_id))))


    # ---- trainers ----------------------------------------------------------
    def search_trainers(
        self,
        name: str,
        *,
        fuzzy: Optional[bool] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.TrainerListResponse:
        """Find greyhound trainers by name and get the trainer IDs used across the profile, runners and
        results endpoints.

        ``GET /trainers/search``

        Args:
            name: Trainer name or part of it.
            fuzzy: Send true to find the name when it is spelt a little differently. Apostrophes, spaces
                and capitals make no difference, and small spelling mistakes are forgiven. The closest
                names come first, each with match_type and match_score.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.TrainerListResponse, self.get("/trainers/search", {"name": name, "fuzzy": fuzzy, "cursor": cursor, "limit": limit}))

    def trainer(self, trainer_id: int) -> t.TrainerResponse:
        """A trainer's profile with factual aggregates: runners and wins over the last 12 months,
        strike rate and the per-track breakdown.

        ``GET /trainers/{trainer_id}``
        """
        return cast(t.TrainerResponse, self.get("/trainers/{trainer_id}".format(trainer_id=_enc(trainer_id))))

    def trainer_runners(
        self,
        trainer_id: int,
        *,
        region: Optional[Region] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.TrainerEntryListResponse:
        """Every upcoming declared runner for a trainer across GB, AU and IE, with race, trap, grade,
        distance and track-local start time.

        ``GET /trainers/{trainer_id}/runners``

        Args:
            region: Filter by region code: GB, AU or IE.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.TrainerEntryListResponse, self.get("/trainers/{trainer_id}/runners".format(trainer_id=_enc(trainer_id)), {"region": region, "cursor": cursor, "limit": limit}))

    def trainer_results(
        self,
        trainer_id: int,
        *,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.TrainerRunListResponse:
        """A trainer's historical results, newest first: every runner with race, position, price and
        time, filterable by date range.

        ``GET /trainers/{trainer_id}/results``

        Args:
            date_from: Start of the date range, track-local calendar date (YYYY-MM-DD).
            date_to: End of the date range, track-local calendar date, inclusive.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.TrainerRunListResponse, self.get("/trainers/{trainer_id}/results".format(trainer_id=_enc(trainer_id)), {"date_from": date_from, "date_to": date_to, "cursor": cursor, "limit": limit}))

    def trainer_stats(
        self,
        trainer_id: int,
        *,
        months: Optional[int] = None,
        track_id: Optional[int] = None,
        distance_m: Optional[int] = None,
        grade: Optional[str] = None,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        group_by: Optional[Literal["year", "month"]] = None,
    ) -> t.TrainerStatsResponse:
        """Strike rate for one trainer split by track, distance, trap and grade over a rolling window,
        answering how a yard performs AT A GIVEN TRACK, which a flat results list cannot.

        Live Plus plan.

        ``GET /trainers/{trainer_id}/stats``

        Args:
            months: Rolling window in months. Default 12, maximum 60.
            track_id: Restrict every split to one track.
            distance_m: Restrict every split to one distance.
            grade: Restrict every split to one grade.
            date_from: The first day to count, by the date at the track. Every split goes by it. Without
                date_to it runs up to today.
            date_to: The last day to count, itself included. Without date_from it goes back to the first
                run held.
            group_by: Get the record period by period as well, in by_period: year or month. Without
                dates or months, year covers this year and the four before it, and month this month and
                the eleven before it.
        """
        return cast(t.TrainerStatsResponse, self.get("/trainers/{trainer_id}/stats".format(trainer_id=_enc(trainer_id)), {"months": months, "track_id": track_id, "distance_m": distance_m, "grade": grade, "date_from": date_from, "date_to": date_to, "group_by": group_by}))


    # ---- owners ------------------------------------------------------------
    def search_owners(
        self,
        name: str,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.OwnerListResponse:
        """Find greyhound owners and syndicates by name, the entry point for owner IDs used on the
        owner profile endpoint.

        ``GET /owners/search``

        Args:
            name: Owner or syndicate name, or part of it.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.OwnerListResponse, self.get("/owners/search", {"name": name, "cursor": cursor, "limit": limit}))

    def owner(self, owner_id: int) -> t.OwnerResponse:
        """An owner or syndicate in full: registered greyhounds, upcoming entries and the results
        achieved under the ownership.

        ``GET /owners/{owner_id}``
        """
        return cast(t.OwnerResponse, self.get("/owners/{owner_id}".format(owner_id=_enc(owner_id))))

    def owner_stats(
        self,
        owner_id: int,
        *,
        months: Optional[int] = None,
        track_id: Optional[int] = None,
    ) -> t.OwnerStatsResponse:
        """Strike rate for one ownership by track, distance, trap and grade, and by trainer, the
        question only an owner can answer: which yards is this ownership actually winning with.

        Live Plus plan.

        ``GET /owners/{owner_id}/stats``

        Args:
            months: Rolling window in months. Default 12, maximum 60.
            track_id: Restrict every split to one track.
        """
        return cast(t.OwnerStatsResponse, self.get("/owners/{owner_id}/stats".format(owner_id=_enc(owner_id)), {"months": months, "track_id": track_id}))


    # ---- tracks ------------------------------------------------------------
    def tracks(self, *, ids: Optional[IdsLike] = None, region: Optional[Region] = None) -> t.TrackListResponse:
        """Every GB, AU and IE greyhound track that has raced in the last two weeks (courses currently
        running, not the all-time roster) with its region, IANA timezone, active flag, coordinates,
        the distances raced there and the grades it has actually carded in the last four weeks.

        ``GET /tracks``

        Args:
            ids: Fetch a known set in one call, up to 50 ids, dash or comma separated, e.g.
                ?ids=2765720978-1237493697. Composes with every other filter, and each id costs one
                call against your rate limit. If any id has no record the whole request is refused
                with 400 invalid_id naming it, rather than quietly returning the rest.
            region: Filter by region code: GB, AU or IE.
        """
        return cast(t.TrackListResponse, self.get("/tracks", {"ids": ids, "region": region}))

    def track(self, track_id: int) -> t.TrackResponse:
        """One track's record: name, region, timezone, coordinates, active status, every distance raced
        there and the grades carded in the last four weeks.

        ``GET /tracks/{track_id}``
        """
        return cast(t.TrackResponse, self.get("/tracks/{track_id}".format(track_id=_enc(track_id))))

    def track_races(
        self,
        track_id: int,
        *,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        status: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
        page: Optional[int] = None,
    ) -> t.RaceListResponse:
        """Racecards and results at one track, filterable by track-local date range and lifecycle
        status.

        ``GET /tracks/{track_id}/races``

        Args:
            date_from: Start of the date range, track-local calendar date (YYYY-MM-DD).
            date_to: End of the date range, track-local calendar date, inclusive.
            status: Lifecycle filter, as on Search races.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
            page: Page number (1-based), a simpler alternative to cursor. When set, the response
                also returns meta.page, meta.per_page, meta.total, meta.total_pages, meta.next_page
                and meta.prev_page. The first page carries these even without page. Prefer cursor
                for long lists; use page for browsing or date-filtered queries.
        """
        return cast(t.RaceListResponse, self.get("/tracks/{track_id}/races".format(track_id=_enc(track_id)), {"date_from": date_from, "date_to": date_to, "status": status, "cursor": cursor, "limit": limit, "page": page}))

    def track_stats(self, track_id: int) -> t.TrackStatsResponse:
        """Descriptive statistics for a track: trap-by-trap win counts and percentages per distance,
        and the track record at each distance, recomputed nightly from results.

        ``GET /tracks/{track_id}/stats``
        """
        return cast(t.TrackStatsResponse, self.get("/tracks/{track_id}/stats".format(track_id=_enc(track_id))))

    def track_trap_history(self, track_id: int, distance_m: int) -> t.TrapHistoryResponse:
        """Whether a trap wins more or less than it did: each trap's wins over the last 90 days beside
        the year before, at one distance, with the last twelve months one by one.

        ``GET /tracks/{track_id}/trap-history``

        Args:
            distance_m: Race distance in metres. A distance not raced at the track is a 404, which lists
                those that are.
        """
        return cast(t.TrapHistoryResponse, self.get("/tracks/{track_id}/trap-history".format(track_id=_enc(track_id)), {"distance_m": distance_m}))

    def track_standard_times(
        self,
        track_id: int,
        *,
        distance_m: Optional[int] = None,
        grade: Optional[str] = None,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        going: Optional[Literal["fast", "slightly_fast", "standard", "slightly_slow", "slow"]] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.StandardTimeListResponse:
        """What a normal winning time and a normal sectional are at a track, for each distance and
        grade: the middle value and the range that half of them fall in, over any period of up to a
        year.

        ``GET /tracks/{track_id}/standard-times``

        Args:
            distance_m: One race distance in metres. Leave it out for every distance at the track. A
                distance not raced there answers 404 and lists the ones that are.
            grade: One grade, such as A3. Leave it out for every grade, a row for each.
            date_from: The first day to count, by the date at the track. Leave out both dates for the
                last 365 days.
            date_to: The last day to count, itself included. Both dates together cover up to 366 days.
            going: Only races run on this going, in Great Britain and Ireland. Australian going is a
                word with no figure, so it is in none of these. See where each going band starts and
                ends.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.StandardTimeListResponse, self.get("/tracks/{track_id}/standard-times".format(track_id=_enc(track_id)), {"distance_m": distance_m, "grade": grade, "date_from": date_from, "date_to": date_to, "going": going, "cursor": cursor, "limit": limit}))

    def track_fastest(
        self,
        track_id: int,
        distance_m: int,
        *,
        date_from: Optional[DateLike] = None,
        date_to: Optional[DateLike] = None,
        measure: Optional[Literal["run_time_s", "adjusted_time_s", "sectional_s"]] = None,
        one_per_dog: Optional[bool] = None,
        race_type: Optional[Literal["Flat", "Hurdles"]] = None,
        limit: Optional[int] = None,
    ) -> t.FastestRunListResponse:
        """The fastest runs over one distance at a track in any period, ranked by run time, by adjusted
        time or by first sectional, up to 50 of them, each with the dog, going, grade, race and date.

        ``GET /tracks/{track_id}/fastest``

        Args:
            distance_m: The race distance in metres. A distance not raced there answers 404 and lists
                the ones that are.
            date_from: The first day to count, by the date at the track. Leave out both dates for the
                last 30 days.
            date_to: The last day to count, itself included. Leave it out for up to today.
            measure: What to rank by: run_time_s, the dog's own time to the line, which is used when you
                leave this out; adjusted_time_s, that time with the going allowed for; or sectional_s,
                the time to the first timing point.
            one_per_dog: true gives each dog once, with its fastest run. Without it a dog is listed for
                every run that is fast enough.
            race_type: Only Flat races or only Hurdles.
            limit: How many to list, 1–50. Defaults to 50.
        """
        return cast(t.FastestRunListResponse, self.get("/tracks/{track_id}/fastest".format(track_id=_enc(track_id)), {"distance_m": distance_m, "date_from": date_from, "date_to": date_to, "measure": measure, "one_per_dog": one_per_dog, "race_type": race_type, "limit": limit}))

    def track_weather_effect(self, track_id: int, distance_m: int) -> t.WeatherEffectResponse:
        """What rain, wind and temperature usually do to run times at a track over one distance: the
        change in seconds for each band of weather, its likely range, and the runs, races and meetings
        behind it.

        ``GET /tracks/{track_id}/weather-effect``

        Args:
            distance_m: The race distance in metres. Needed: the same weather can matter over one
                distance and not another. A distance not raced there answers 404 and lists the ones that
                are.
        """
        return cast(t.WeatherEffectResponse, self.get("/tracks/{track_id}/weather-effect".format(track_id=_enc(track_id)), {"distance_m": distance_m}))


    # ---- breeding ----------------------------------------------------------
    def sires(
        self,
        *,
        name: Optional[str] = None,
        sort: Optional[str] = None,
        min_runs: Optional[int] = None,
        active: Optional[bool] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.ParentListResponse:
        """Every sire we hold figures for, searchable by name and sortable by runs, strike rate, wins
        against the market, early pace or debut wins. Great Britain and Ireland.

        ``GET /sires``

        Args:
            name: Part of the sire's name, two characters or more. Case, spacing and a country
                suffix are ignored.
            sort: What to sort by, highest first: runs (the default), offspring, active_offspring,
                wins, win_pct, place_pct, actual_vs_expected, early_pace_pct, debut_win_pct or
                last_run. name sorts A to Z. A sire whose figure could not be measured sorts last.
            min_runs: Only sires whose offspring have at least this many runs. Defaults to 100; 0
                lists everyone.
            active: true for sires with offspring that have raced in the last 90 days.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.ParentListResponse, self.get("/sires", {"name": name, "sort": sort, "min_runs": min_runs, "active": active, "cursor": cursor, "limit": limit}))

    def sire_stats(self, sire_id: int) -> t.ParentStatsResponse:
        """How a sire's offspring run: strike rate, wins against the market, early pace and debut wins,
        whole and split by region, distance, trap, age and track.

        Live Plus plan.

        ``GET /sires/{sire_id}/stats``
        """
        return cast(t.ParentStatsResponse, self.get("/sires/{sire_id}/stats".format(sire_id=_enc(sire_id))))

    def sire_progeny(
        self,
        sire_id: int,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.ProgenyListResponse:
        """Every recorded offspring of a sire with each dog's career aggregates, the pedigree view for
        greyhound breeding research.

        ``GET /sires/{sire_id}/progeny``

        Args:
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.ProgenyListResponse, self.get("/sires/{sire_id}/progeny".format(sire_id=_enc(sire_id)), {"cursor": cursor, "limit": limit}))

    def dams(
        self,
        *,
        name: Optional[str] = None,
        sort: Optional[str] = None,
        min_runs: Optional[int] = None,
        active: Optional[bool] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.ParentListResponse:
        """Every dam we hold figures for, searchable by name and sortable by runs, strike rate, wins
        against the market, early pace or debut wins. Great Britain and Ireland.

        ``GET /dams``

        Args:
            name: Part of the dam's name, two characters or more. Case, spacing and a country suffix
                are ignored.
            sort: What to sort by, highest first: runs (the default), offspring, active_offspring,
                wins, win_pct, place_pct, actual_vs_expected, early_pace_pct, debut_win_pct or
                last_run. name sorts A to Z. A dam whose figure could not be measured sorts last.
            min_runs: Only dams whose offspring have at least this many runs. Defaults to 100; 0
                lists everyone.
            active: true for dams with offspring that have raced in the last 90 days.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.ParentListResponse, self.get("/dams", {"name": name, "sort": sort, "min_runs": min_runs, "active": active, "cursor": cursor, "limit": limit}))

    def dam_stats(self, dam_id: int) -> t.ParentStatsResponse:
        """How a dam's offspring run: strike rate, wins against the market, early pace and debut wins,
        whole and split by region, distance, trap, age and track.

        Live Plus plan.

        ``GET /dams/{dam_id}/stats``
        """
        return cast(t.ParentStatsResponse, self.get("/dams/{dam_id}/stats".format(dam_id=_enc(dam_id))))

    def dam_progeny(
        self,
        dam_id: int,
        *,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.ProgenyListResponse:
        """Every recorded offspring of a dam with each dog's career aggregates, mirroring the sire
        progeny endpoint.

        ``GET /dams/{dam_id}/progeny``

        Args:
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.ProgenyListResponse, self.get("/dams/{dam_id}/progeny".format(dam_id=_enc(dam_id)), {"cursor": cursor, "limit": limit}))


    # ---- platform ----------------------------------------------------------
    def status(self) -> t.StatusResponse:
        """Live health of the data pipeline: last sync per region, races currently awaiting results,
        and 24-hour delay statistics, the same numbers shown on the public status page.

        ``GET /status``
        """
        return cast(t.StatusResponse, self.get("/status"))

    def coverage(self, *, date: Optional[DateLike] = None, region: Optional[Region] = None) -> t.CoverageResponse:
        """Every track and day: races carded, run, resulted and abandoned, with anything
        we never received named. On every key.

        ``GET /coverage``

        Args:
            date: The day, as a UTC date, which is the racing day in every country we carry.
                Defaults to today. The ledger runs from 1 December 2022 to tomorrow.
            region: GB, IE or AU. Omit for all three.
        """
        return cast(t.CoverageResponse, self.get("/coverage", {"date": date, "region": region}))

    def usage(self) -> t.UsageResponse:
        """Your own API key's consumption: requests today and this billing month, your plan's limits,
        and when each window resets.

        ``GET /usage``
        """
        return cast(t.UsageResponse, self.get("/usage"))

    def archive(
        self,
        *,
        region: Optional[Region] = None,
        tracks: Optional[bool] = None,
    ) -> t.ArchiveResponse:
        """The size of the dataset, counted rather than claimed: how many dogs, trainers, owners and
        tracks exist, how many runs and meetings, how many pace profiles and trap tables have been
        built, and races by track and distance with the earliest and latest date and how many carry
        starting prices, exchange prices and sectionals.

        ``GET /archive``

        Args:
            region: GB, AU or IE. Omit for every region.
            tracks: false returns tracks empty, for a short answer with the field dates and the totals.
                Defaults to true.
        """
        return cast(t.ArchiveResponse, self.get("/archive", {"region": region, "tracks": tracks}))

    def archive_completeness(
        self,
        *,
        field: Optional[str] = None,
        year_from: Optional[int] = None,
        year_to: Optional[int] = None,
        min_share: Optional[float] = None,
        every_year: Optional[bool] = None,
        region: Optional[Region] = None,
        track_id: Optional[int] = None,
        by: Optional[Literal["track", "distance"]] = None,
        distance_m: Optional[int] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> t.FieldCompletenessListResponse:
        """How full each field is at each track in each year: of the dogs that were placed, how many
        have a sectional, a going, a starting price or any of 15 fields. It also finds the tracks that
        have every field you need in every year you want to test.

        ``GET /archive/completeness``

        Args:
            field: One field or several, comma separated: run_time_s, adjusted_time_s, sectional_s,
                going, weight_kg, trainer, owner, comment, weather, sp, back_price, lay_price, grade,
                prize_money or scheduled_start, which is a published start time. Leave it out for all of
                them.
            year_from: The first year, such as 2018.
            year_to: The last year. Defaults to the year we are in.
            min_share: Only rows where at least this share of placed runners has the value, from 0 to 1:
                0.9 is 90%.
            every_year: true gives only the tracks that reach min_share on every field asked for in
                every year of the range, in one row for each track and field. It needs year_from and
                min_share.
            region: Only tracks in this country: GB, AU or IE.
            track_id: Filter to a single track. Track IDs come from List tracks.
            by: track counts all distances at a track together, with distance_m null. distance gives
                each distance a row of its own. Defaults to track.
            distance_m: Only this distance, in metres, at each track.
            cursor: Opaque pagination cursor from the previous response's meta.next_cursor.
            limit: Page size, 1–50. Defaults to 50. A larger value is read as 50, not refused.
        """
        return cast(t.FieldCompletenessListResponse, self.get("/archive/completeness", {"field": field, "year_from": year_from, "year_to": year_to, "min_share": min_share, "every_year": every_year, "region": region, "track_id": track_id, "by": by, "distance_m": distance_m, "cursor": cursor, "limit": limit}))

    def reference(self) -> t.ReferenceResponse:
        """Decode tables for the whole API: race grades, regions and timezones, going descriptions and
        runner statuses.

        ``GET /reference``
        """
        return cast(t.ReferenceResponse, self.get("/reference"))

    def faq(
        self,
        *,
        q: Optional[str] = None,
        group: Optional[str] = None,
        page: Optional[int] = None,
        per_page: Optional[int] = None,
    ) -> t.FAQAnswerListResponse:
        """Our own answers about keys, plans, limits, errors and the data. Nothing is counted.

        ``GET /faq``

        Args:
            q: A question in plain words. The answers that fit come first.
            group: One group of answers.
            page: The page, from 1.
            per_page: Answers on a page.
        """
        return cast(t.FAQAnswerListResponse, self.get("/faq", {"q": q, "group": group, "page": page, "per_page": per_page}))

    def faq_answer(self, faq_id: str) -> t.FAQAnswerResponse:
        """One answer by its id, such as faq_257. Nothing is counted.

        ``GET /faq/{faq_id}``
        """
        return cast(t.FAQAnswerResponse, self.get("/faq/{faq_id}".format(faq_id=_enc(faq_id))))

