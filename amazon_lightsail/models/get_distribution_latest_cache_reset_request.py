from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDistributionLatestCacheResetRequest(SdkBaseModel):
    distribution_name: Optional[str] = Field(default=UNSET, alias="distributionName")
    """The name of the distribution for which to return the timestamp of the last cache reset. Use the GetDistributions
    action to get a list of distribution names that you can specify. When omitted, the response includes the latest
    cache reset timestamp of all your distributions."""


class GetDistributionLatestCacheResetRequestDict(TypedDict):
    distribution_name: NotRequired[str]
