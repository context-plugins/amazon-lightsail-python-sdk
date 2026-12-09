from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_key import AccessKey, AccessKeyDict


class GetBucketAccessKeysResult(SdkBaseModel):
    access_keys: Optional[list[AccessKey]] = Field(default=UNSET, alias="accessKeys")
    """An object that describes the access keys for the specified bucket."""


class GetBucketAccessKeysResultDict(TypedDict):
    access_keys: NotRequired[list[AccessKeyDict]]
