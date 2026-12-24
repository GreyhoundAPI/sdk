# Changelog

What changes in the API itself is in its own [changelog](https://greyhoundapi.com/documentation/changelog).

## 2.0.1

- The going filter is described the right way round: a plus figure is a fast track, a minus figure a slow one. The old comments said the opposite. The code only passes the word on, so nothing you wrote needs changing unless you worked out fast or slow from the figure yourself.
- The going filter covers Great Britain only: no going is published for Irish or Australian races.
- PHP is on Packagist: `composer require greyhoundapi/sdk`.

## 2.0.0

- From 35 endpoints to 64, with Ireland added. See [Moving from version 1](README.md#moving-from-version-1).
