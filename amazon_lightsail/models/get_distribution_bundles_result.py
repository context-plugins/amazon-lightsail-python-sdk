from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .distribution_bundle import DistributionBundle, DistributionBundleDict


class GetDistributionBundlesResult(SdkBaseModel):
    bundles: Optional[list[DistributionBundle]] = UNSET
    """An object that describes a distribution bundle."""


class GetDistributionBundlesResultDict(TypedDict):
    bundles: NotRequired[list[DistributionBundleDict]]
