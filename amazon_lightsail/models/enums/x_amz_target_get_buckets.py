from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBuckets(str, Enum):
    LIGHTSAIL_20161128_GET_BUCKETS = "Lightsail_20161128.GetBuckets"

    __str__ = str.__str__


XAmzTargetGetBucketsOrStr: TypeAlias = Annotated[XAmzTargetGetBuckets | str, open_enum_validator(XAmzTargetGetBuckets)]
