from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class GetOperationsForResourceResult(SdkBaseModel):
    operations: Optional[list[Operation]] = UNSET
    """An array of objects that describe the result of the action, such as the status of the request, the timestamp of
    the request, and the resources affected by the request."""

    next_page_count: Optional[str] = Field(default=UNSET, alias="nextPageCount")
    """(Discontinued) Returns the number of pages of results that remain. In releases prior to June 12, 2017, this
    parameter returned null by the API. It is now discontinued, and the API returns the next page token parameter
    instead."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetOperationsForResource request
    and specify the next page token using the pageToken parameter."""


class GetOperationsForResourceResultDict(TypedDict):
    operations: NotRequired[list[OperationDict]]
    next_page_count: NotRequired[str]
    next_page_token: NotRequired[str]
