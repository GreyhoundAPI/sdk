"""
Official Python client for the GreyhoundAPI: greyhound racing data for Great Britain, Australia and Ireland.

    from greyhoundapi import GreyhoundAPI

    gapi = GreyhoundAPI(api_key="your key")
    for race in gapi.results_yesterday(region="GB")["data"]:
        print(race["track"]["name"], race["grade"])

Standard library only. Documentation: https://greyhoundapi.com/documentation
"""
from . import types
from .client import DateLike, DateTimeLike, GreyhoundAPI, GreyhoundAPIError, IdsLike, RateLimit, Region, __version__

__all__ = ["GreyhoundAPI", "GreyhoundAPIError", "RateLimit", "Region", "DateLike", "DateTimeLike", "IdsLike", "types", "__version__"]
