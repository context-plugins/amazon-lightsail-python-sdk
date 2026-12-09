from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.access import AccessOrStr


class SetResourceAccessForBucketRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The name of the Lightsail instance for which to set bucket access. The instance must be in a running or stopped
    state."""

    bucket_name: str = Field(alias="bucketName")
    """The name of the bucket for which to set access to another Lightsail resource."""

    access: AccessOrStr
    """The access setting. The following access settings are available: allow - Allows access to the bucket and its
    objects. deny - Denies access to the bucket and its objects. Use this setting to remove access for a resource
    previously set to allow."""


class SetResourceAccessForBucketRequestDict(TypedDict):
    resource_name: str
    bucket_name: str
    access: AccessOrStr
