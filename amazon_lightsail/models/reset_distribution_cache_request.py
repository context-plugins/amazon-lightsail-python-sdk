from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResetDistributionCacheRequest(SdkBaseModel):
    distribution_name: Optional[str] = Field(default=UNSET, alias="distributionName")
    """The name of the distribution for which to reset cache. Use the GetDistributions action to get a list of
    distribution names that you can specify."""


class ResetDistributionCacheRequestDict(TypedDict):
    distribution_name: NotRequired[str]
