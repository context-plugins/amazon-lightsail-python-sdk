from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetResourceAccessForBucket(str, Enum):
    LIGHTSAIL_20161128_SET_RESOURCE_ACCESS_FOR_BUCKET = "Lightsail_20161128.SetResourceAccessForBucket"

    __str__ = str.__str__


XAmzTargetSetResourceAccessForBucketOrStr: TypeAlias = Annotated[
    XAmzTargetSetResourceAccessForBucket | str, open_enum_validator(XAmzTargetSetResourceAccessForBucket)
]
