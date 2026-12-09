from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lightsail_distribution import LightsailDistribution, LightsailDistributionDict


class GetDistributionsResult(SdkBaseModel):
    distributions: Optional[list[LightsailDistribution]] = UNSET
    """An array of objects that describe your distributions."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetDistributions request and
    specify the next page token using the pageToken parameter."""


class GetDistributionsResultDict(TypedDict):
    distributions: NotRequired[list[LightsailDistributionDict]]
    next_page_token: NotRequired[str]
