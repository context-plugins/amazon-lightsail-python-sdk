from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBucketAccessKey(str, Enum):
    LIGHTSAIL_20161128_DELETE_BUCKET_ACCESS_KEY = "Lightsail_20161128.DeleteBucketAccessKey"

    __str__ = str.__str__


XAmzTargetDeleteBucketAccessKeyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBucketAccessKey | str, open_enum_validator(XAmzTargetDeleteBucketAccessKey)
]
