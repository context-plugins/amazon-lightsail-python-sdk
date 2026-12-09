from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetBucketsRequest(SdkBaseModel):
    bucket_name: Optional[str] = Field(default=UNSET, alias="bucketName")
    """The name of the bucket for which to return information. When omitted, the response includes all of your buckets
    in the Amazon Web Services Region where the request is made."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetBuckets request. If your results are paginated, the response will return a next page token that you can specify
    as the page token in a subsequent request."""

    include_connected_resources: Optional[bool] = Field(default=UNSET, alias="includeConnectedResources")
    """A Boolean value that indicates whether to include Lightsail instances that were given access to the bucket using
    the SetResourceAccessForBucket action."""

    include_cors: Optional[bool] = Field(default=UNSET, alias="includeCors")
    """A Boolean value that indicates whether to include Lightsail bucket CORS configuration in the response. For more
    information, see Configuring cross-origin resource sharing (CORS). This parameter is only supported when getting a
    single bucket with bucketName specified. The default value for this parameter is False."""


class GetBucketsRequestDict(TypedDict):
    bucket_name: NotRequired[str]
    page_token: NotRequired[str]
    include_connected_resources: NotRequired[bool]
    include_cors: NotRequired[bool]
