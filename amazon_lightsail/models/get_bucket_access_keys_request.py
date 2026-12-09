from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBucketAccessKeysRequest(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the bucket for which to return access keys."""


class GetBucketAccessKeysRequestDict(TypedDict):
    bucket_name: str
