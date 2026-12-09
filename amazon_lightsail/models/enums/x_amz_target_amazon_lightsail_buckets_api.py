from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailBucketsApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_BUCKET = "Lightsail_20161128.CreateBucket"

    __str__ = str.__str__


XAmzTargetAmazonLightsailBucketsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailBucketsApi | str, open_enum_validator(XAmzTargetAmazonLightsailBucketsApi)
]
