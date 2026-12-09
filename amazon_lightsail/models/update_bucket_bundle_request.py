from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateBucketBundleRequest(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the bucket for which to update the bundle."""

    bundle_id: str = Field(alias="bundleId")
    """The ID of the new bundle to apply to the bucket. Use the GetBucketBundles action to get a list of bundle IDs that
    you can specify."""


class UpdateBucketBundleRequestDict(TypedDict):
    bucket_name: str
    bundle_id: str
