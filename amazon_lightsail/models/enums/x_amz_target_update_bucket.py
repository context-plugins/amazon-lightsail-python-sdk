from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBucket(str, Enum):
    LIGHTSAIL_20161128_UPDATE_BUCKET = "Lightsail_20161128.UpdateBucket"

    __str__ = str.__str__


XAmzTargetUpdateBucketOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBucket | str, open_enum_validator(XAmzTargetUpdateBucket)
]
