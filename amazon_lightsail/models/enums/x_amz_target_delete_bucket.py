from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBucket(str, Enum):
    LIGHTSAIL_20161128_DELETE_BUCKET = "Lightsail_20161128.DeleteBucket"

    __str__ = str.__str__


XAmzTargetDeleteBucketOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBucket | str, open_enum_validator(XAmzTargetDeleteBucket)
]
