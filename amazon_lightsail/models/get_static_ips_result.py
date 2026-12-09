from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .static_ip import StaticIp, StaticIpDict


class GetStaticIpsResult(SdkBaseModel):
    static_ips: Optional[list[StaticIp]] = Field(default=UNSET, alias="staticIps")
    """An array of key-value pairs containing information about your get static IPs request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetStaticIps request and specify
    the next page token using the pageToken parameter."""


class GetStaticIpsResultDict(TypedDict):
    static_ips: NotRequired[list[StaticIpDict]]
    next_page_token: NotRequired[str]
