from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.get_object import GetObjectOrStr


class AccessRules(SdkBaseModel):
    get_object: Optional[GetObjectOrStr] = Field(default=UNSET, alias="getObject")
    """Specifies the anonymous access to all objects in a bucket. The following options can be specified: public - Sets
    all objects in the bucket to public (read-only), making them readable by anyone in the world. If the getObject value
    is set to public, then all objects in the bucket default to public regardless of the allowPublicOverrides value.
    private - Sets all objects in the bucket to private, making them readable only by you or anyone you give access to.
    If the getObject value is set to private, and the allowPublicOverrides value is set to true, then all objects in the
    bucket default to privat"""

    allow_public_overrides: Optional[bool] = Field(default=UNSET, alias="allowPublicOverrides")
    """A Boolean value that indicates whether the access control list (ACL) permissions that are applied to individual
    objects override the getObject option that is currently specified. When this is true, you can use the PutObjectAcl
    Amazon S3 API action to set individual objects to public (read-only) using the public-read ACL, or to private using
    the private ACL."""


class AccessRulesDict(TypedDict):
    get_object: NotRequired[GetObjectOrStr]
    allow_public_overrides: NotRequired[bool]
