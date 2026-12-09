from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket_bundle import BucketBundle, BucketBundleDict


class GetBucketBundlesResult(SdkBaseModel):
    bundles: Optional[list[BucketBundle]] = UNSET
    """An object that describes bucket bundles."""


class GetBucketBundlesResultDict(TypedDict):
    bundles: NotRequired[list[BucketBundleDict]]
