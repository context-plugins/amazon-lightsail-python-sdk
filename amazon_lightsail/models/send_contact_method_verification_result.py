from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation_amazon_lightsail_buckets_api import (
    OperationAmazonLightsailBucketsApi,
    OperationAmazonLightsailBucketsApiDict,
)


class SendContactMethodVerificationResult(SdkBaseModel):
    operations: Optional[list[OperationAmazonLightsailBucketsApi]] = UNSET
    """An array of objects that describe the result of the action, such as the status of the request, the timestamp of
    the request, and the resources affected by the request."""


class SendContactMethodVerificationResultDict(TypedDict):
    operations: NotRequired[list[OperationAmazonLightsailBucketsApiDict]]
