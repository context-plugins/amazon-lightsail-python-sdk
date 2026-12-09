from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateBucketRequest(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name for the bucket. For more information about bucket names, see Bucket naming rules in Amazon Lightsail in
    the Amazon Lightsail Developer Guide."""

    bundle_id: str = Field(alias="bundleId")
    """The ID of the bundle to use for the bucket. A bucket bundle specifies the monthly cost, storage space, and data
    transfer quota for a bucket. Use the GetBucketBundles action to get a list of bundle IDs that you can specify. Use
    the UpdateBucketBundle action to change the bundle after the bucket is created."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the bucket during creation. Use the TagResource action to tag the
    bucket after it's created."""

    enable_object_versioning: Optional[bool] = Field(default=UNSET, alias="enableObjectVersioning")
    """A Boolean value that indicates whether to enable versioning of objects in the bucket. For more information about
    versioning, see Enabling and suspending object versioning in a bucket in Amazon Lightsail in the Amazon Lightsail
    Developer Guide."""


class CreateBucketRequestDict(TypedDict):
    bucket_name: str
    bundle_id: str
    tags: NotRequired[list[TagModelDict]]
    enable_object_versioning: NotRequired[bool]
