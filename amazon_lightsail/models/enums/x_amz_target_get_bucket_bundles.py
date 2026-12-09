from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBucketBundles(str, Enum):
    LIGHTSAIL_20161128_GET_BUCKET_BUNDLES = "Lightsail_20161128.GetBucketBundles"

    __str__ = str.__str__


XAmzTargetGetBucketBundlesOrStr: TypeAlias = Annotated[
    XAmzTargetGetBucketBundles | str, open_enum_validator(XAmzTargetGetBucketBundles)
]
