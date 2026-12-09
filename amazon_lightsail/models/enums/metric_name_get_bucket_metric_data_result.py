from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameGetBucketMetricDataResult(str, Enum):
    """The name of the metric returned."""

    BUCKET_SIZE_BYTES = "BucketSizeBytes"
    NUMBER_OF_OBJECTS = "NumberOfObjects"

    __str__ = str.__str__


MetricNameGetBucketMetricDataResultOrStr: TypeAlias = Annotated[
    MetricNameGetBucketMetricDataResult | str, open_enum_validator(MetricNameGetBucketMetricDataResult)
]
