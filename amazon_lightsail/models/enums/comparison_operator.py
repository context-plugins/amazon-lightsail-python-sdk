from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperator(str, Enum):
    """The arithmetic operation used when comparing the specified statistic and threshold."""

    GREATER_THAN_OR_EQUAL_TO_THRESHOLD = "GreaterThanOrEqualToThreshold"
    GREATER_THAN_THRESHOLD = "GreaterThanThreshold"
    LESS_THAN_THRESHOLD = "LessThanThreshold"
    LESS_THAN_OR_EQUAL_TO_THRESHOLD = "LessThanOrEqualToThreshold"

    __str__ = str.__str__


ComparisonOperatorOrStr: TypeAlias = Annotated[ComparisonOperator | str, open_enum_validator(ComparisonOperator)]
