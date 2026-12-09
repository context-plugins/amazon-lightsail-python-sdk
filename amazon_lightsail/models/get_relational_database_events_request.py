from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRelationalDatabaseEventsRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of the database from which to get events."""

    duration_in_minutes: Optional[int] = Field(default=UNSET, alias="durationInMinutes")
    """The number of minutes in the past from which to retrieve events. For example, to get all events from the past 2
    hours, enter 120. Default: 60 The minimum is 1 and the maximum is 14 days (20160 minutes)."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetRelationalDatabaseEvents request. If your results are paginated, the response will return a next page token that
    you can specify as the page token in a subsequent request."""


class GetRelationalDatabaseEventsRequestDict(TypedDict):
    relational_database_name: str
    duration_in_minutes: NotRequired[int]
    page_token: NotRequired[str]
