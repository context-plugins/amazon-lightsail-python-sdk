from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDistributionBundleRequest(SdkBaseModel):
    distribution_name: Optional[str] = Field(default=UNSET, alias="distributionName")
    """The name of the distribution for which to update the bundle. Use the GetDistributions action to get a list of
    distribution names that you can specify."""

    bundle_id: Optional[str] = Field(default=UNSET, alias="bundleId")
    """The bundle ID of the new bundle to apply to your distribution. Use the GetDistributionBundles action to get a
    list of distribution bundle IDs that you can specify."""


class UpdateDistributionBundleRequestDict(TypedDict):
    distribution_name: NotRequired[str]
    bundle_id: NotRequired[str]
