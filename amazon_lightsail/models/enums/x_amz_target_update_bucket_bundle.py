from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBucketBundle(str, Enum):
    LIGHTSAIL_20161128_UPDATE_BUCKET_BUNDLE = "Lightsail_20161128.UpdateBucketBundle"

    __str__ = str.__str__


XAmzTargetUpdateBucketBundleOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBucketBundle | str, open_enum_validator(XAmzTargetUpdateBucketBundle)
]
