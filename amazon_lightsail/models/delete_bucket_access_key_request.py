from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBucketAccessKeyRequest(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the bucket that the access key belongs to."""

    access_key_id: str = Field(alias="accessKeyId")
    """The ID of the access key to delete. Use the GetBucketAccessKeys action to get a list of access key IDs that you
    can specify."""


class DeleteBucketAccessKeyRequestDict(TypedDict):
    bucket_name: str
    access_key_id: str
