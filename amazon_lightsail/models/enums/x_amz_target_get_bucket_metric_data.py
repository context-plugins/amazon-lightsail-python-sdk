from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBucketMetricData(str, Enum):
    LIGHTSAIL_20161128_GET_BUCKET_METRIC_DATA = "Lightsail_20161128.GetBucketMetricData"

    __str__ = str.__str__


XAmzTargetGetBucketMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetBucketMetricData | str, open_enum_validator(XAmzTargetGetBucketMetricData)
]
