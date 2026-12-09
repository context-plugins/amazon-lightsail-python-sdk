from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateBucketAccessKey(str, Enum):
    LIGHTSAIL_20161128_CREATE_BUCKET_ACCESS_KEY = "Lightsail_20161128.CreateBucketAccessKey"

    __str__ = str.__str__


XAmzTargetCreateBucketAccessKeyOrStr: TypeAlias = Annotated[
    XAmzTargetCreateBucketAccessKey | str, open_enum_validator(XAmzTargetCreateBucketAccessKey)
]
