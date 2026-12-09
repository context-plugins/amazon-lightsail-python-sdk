from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_key import AccessKey, AccessKeyDict
from .operation_amazon_lightsail_buckets_api import (
    OperationAmazonLightsailBucketsApi,
    OperationAmazonLightsailBucketsApiDict,
)


class CreateBucketAccessKeyResult(SdkBaseModel):
    access_key: Optional[AccessKey] = Field(default=UNSET, alias="accessKey")
    operations: Optional[list[OperationAmazonLightsailBucketsApi]] = UNSET
    """An array of objects that describe the result of the action, such as the status of the request, the timestamp of
    the request, and the resources affected by the request."""


class CreateBucketAccessKeyResultDict(TypedDict):
    access_key: NotRequired[AccessKeyDict]
    operations: NotRequired[list[OperationAmazonLightsailBucketsApiDict]]
