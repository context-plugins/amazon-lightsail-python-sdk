from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .relational_database_event import RelationalDatabaseEvent, RelationalDatabaseEventDict


class GetRelationalDatabaseEventsResult(SdkBaseModel):
    relational_database_events: Optional[list[RelationalDatabaseEvent]] = Field(
        default=UNSET, alias="relationalDatabaseEvents"
    )
    """An object describing the result of your get relational database events request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetRelationalDatabaseEvents request
    and specify the next page token using the pageToken parameter."""


class GetRelationalDatabaseEventsResultDict(TypedDict):
    relational_database_events: NotRequired[list[RelationalDatabaseEventDict]]
    next_page_token: NotRequired[str]
