from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Statistic(str, Enum):
    """The statistic for the metric associated with the alarm. The following statistics are available: Minimum - The
    lowest value observed during the specified period. Use this value to determine low volumes of activity for your
    application. Maximum - The highest value observed during the specified period. Use this value to determine high
    volumes of activity for your application. Sum - All values submitted for the matching metric added together. You can
    use this statistic to determine the total volume of a metric. Average - The value of Sum / SampleCount during the
    specified period. By comparing this"""

    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"
    SUM = "Sum"
    AVERAGE = "Average"
    SAMPLE_COUNT = "SampleCount"

    __str__ = str.__str__


StatisticOrStr: TypeAlias = Annotated[Statistic | str, open_enum_validator(Statistic)]
