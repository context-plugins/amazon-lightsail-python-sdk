from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBucketAccessKeys(str, Enum):
    LIGHTSAIL_20161128_GET_BUCKET_ACCESS_KEYS = "Lightsail_20161128.GetBucketAccessKeys"

    __str__ = str.__str__


XAmzTargetGetBucketAccessKeysOrStr: TypeAlias = Annotated[
    XAmzTargetGetBucketAccessKeys | str, open_enum_validator(XAmzTargetGetBucketAccessKeys)
]
