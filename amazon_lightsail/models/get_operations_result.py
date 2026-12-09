from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class GetOperationsResult(SdkBaseModel):
    operations: Optional[list[Operation]] = UNSET
    """An array of objects that describe the result of the action, such as the status of the request, the timestamp of
    the request, and the resources affected by the request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetOperations request and specify
    the next page token using the pageToken parameter."""


class GetOperationsResultDict(TypedDict):
    operations: NotRequired[list[OperationDict]]
    next_page_token: NotRequired[str]
