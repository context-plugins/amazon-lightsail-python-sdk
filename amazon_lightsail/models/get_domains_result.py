from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain import Domain, DomainDict


class GetDomainsResult(SdkBaseModel):
    domains: Optional[list[Domain]] = UNSET
    """An array of key-value pairs containing information about each of the domain entries in the user's account."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetDomains request and specify the
    next page token using the pageToken parameter."""


class GetDomainsResultDict(TypedDict):
    domains: NotRequired[list[DomainDict]]
    next_page_token: NotRequired[str]
