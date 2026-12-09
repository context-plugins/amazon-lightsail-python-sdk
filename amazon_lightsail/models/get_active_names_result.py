from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetActiveNamesResult(SdkBaseModel):
    active_names: Optional[list[str]] = Field(default=UNSET, alias="activeNames")
    """The list of active names returned by the get active names request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetActiveNames request and specify
    the next page token using the pageToken parameter."""


class GetActiveNamesResultDict(TypedDict):
    active_names: NotRequired[list[str]]
    next_page_token: NotRequired[str]
