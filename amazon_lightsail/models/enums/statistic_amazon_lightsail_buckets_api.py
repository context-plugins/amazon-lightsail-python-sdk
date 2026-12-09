from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticAmazonLightsailBucketsApi(str, Enum):
    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"
    SUM = "Sum"
    AVERAGE = "Average"
    SAMPLE_COUNT = "SampleCount"

    __str__ = str.__str__


StatisticAmazonLightsailBucketsApiOrStr: TypeAlias = Annotated[
    StatisticAmazonLightsailBucketsApi | str, open_enum_validator(StatisticAmazonLightsailBucketsApi)
]
