from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetSetupHistoryRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The name of the resource for which you are requesting information."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetSetupHistory request. If your results are paginated, the response will return a next page token that you can
    specify as the page token in a subsequent request."""


class GetSetupHistoryRequestDict(TypedDict):
    resource_name: str
    page_token: NotRequired[str]
