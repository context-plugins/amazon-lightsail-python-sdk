from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_level_bpa_sync import AccountLevelBpaSync, AccountLevelBpaSyncDict
from .bucket import Bucket, BucketDict


class GetBucketsResult(SdkBaseModel):
    buckets: Optional[list[Bucket]] = UNSET
    """An array of objects that describe buckets."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetBuckets request and specify the
    next page token using the pageToken parameter."""

    account_level_bpa_sync: Optional[AccountLevelBpaSync] = Field(default=UNSET, alias="accountLevelBpaSync")


class GetBucketsResultDict(TypedDict):
    buckets: NotRequired[list[BucketDict]]
    next_page_token: NotRequired[str]
    account_level_bpa_sync: NotRequired[AccountLevelBpaSyncDict]
