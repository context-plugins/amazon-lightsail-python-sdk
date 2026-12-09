from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorPutAlarmRequest(str, Enum):
    """The arithmetic operation to use when comparing the specified statistic to the threshold. The specified statistic
    value is used as the first operand."""

    GREATER_THAN_OR_EQUAL_TO_THRESHOLD = "GreaterThanOrEqualToThreshold"
    GREATER_THAN_THRESHOLD = "GreaterThanThreshold"
    LESS_THAN_THRESHOLD = "LessThanThreshold"
    LESS_THAN_OR_EQUAL_TO_THRESHOLD = "LessThanOrEqualToThreshold"

    __str__ = str.__str__


ComparisonOperatorPutAlarmRequestOrStr: TypeAlias = Annotated[
    ComparisonOperatorPutAlarmRequest | str, open_enum_validator(ComparisonOperatorPutAlarmRequest)
]
