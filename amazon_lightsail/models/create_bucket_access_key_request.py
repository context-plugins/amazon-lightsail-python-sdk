from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateBucketAccessKeyRequest(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the bucket that the new access key will belong to, and grant access to."""


class CreateBucketAccessKeyRequestDict(TypedDict):
    bucket_name: str
