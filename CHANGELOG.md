# Changelog

What changes in the API itself is in its own [changelog](https://greyhoundapi.com/documentation/changelog).

## 2.2.0

- Eleven new calls, in all four languages: what changed on any race (`changes`), what a server that was down has missed (`events`), past races that were corrected (`corrections`), league tables of trainers, owners and dogs (`leaderboards`), whether one dog is held as two records (`dog_identity`), normal times (`track_standard_times`), the fastest runs (`track_fastest`) and what the weather does to times (`track_weather_effect`), how full each field is by track and year (`archive_completeness`), and the answers of the site's FAQ (`faq`, `faq_answer`).
- New filters. `results`: `is_handicap`, `include`, `sort`, `order` and `price_at_seconds_before_off`. `dog_stats`: `grade`, `trap`, `last_n`, `events`, dates and `group_by`. `trainer_stats`: `distance_m`, `grade`, dates and `group_by`. `search_dogs` and `search_trainers`: `fuzzy`. `race_field`: `as_of`. `archive`: `tracks`.
- An answer shown in the README is a real race, so its ids can be opened.
- Code written for 2.1 works as it did.

## 2.1.0

- Five new calls, in all four languages: every change to a card or a result (`race_changes`), how the dogs of a race have run since (`race_next_runs`), the prices of the races about to start (`markets`), the prices through the last three minutes (`race_market_history`), and whether a trap wins more or less than it did (`track_trap_history`).
- Races can be asked for by `updated_since`: only those whose card, runners or result changed. Cards of the hours ahead take `dog_id` and `trainer_id`.
- The README gives the short install lines.
- Python: an answer that breaks off part way raises `GreyhoundAPIError`, like any other lost connection. Before, Python's own `IncompleteRead` came through.

## 2.0.1

- The going filter is described the right way round: a plus figure is a fast track, a minus figure a slow one. The old comments said the opposite. The code only passes the word on, so nothing you wrote needs changing unless you worked out fast or slow from the figure yourself.
- The going filter covers Great Britain only: no going is published for Irish or Australian races.
- PHP is on Packagist: `composer require greyhoundapi/sdk`.

## 2.0.0

- From 35 endpoints to 64, with Ireland added. See [Moving from version 1](README.md#moving-from-version-1).
