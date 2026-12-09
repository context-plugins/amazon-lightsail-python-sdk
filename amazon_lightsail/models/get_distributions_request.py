from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDistributionsRequest(SdkBaseModel):
    distribution_name: Optional[str] = Field(default=UNSET, alias="distributionName")
    """The name of the distribution for which to return information. When omitted, the response includes all of your
    distributions in the Amazon Web Services Region where the request is made."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetDistributions request. If your results are paginated, the response will return a next page token that you can
    specify as the page token in a subsequent request."""


class GetDistributionsRequestDict(TypedDict):
    distribution_name: NotRequired[str]
    page_token: NotRequired[str]
