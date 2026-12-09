from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TreatMissingData(str, Enum):
    """Specifies how the alarm handles missing data points. An alarm can treat missing data in the following ways:
    breaching - Assume the missing data is not within the threshold. Missing data counts towards the number of times the
    metric is not within the threshold. notBreaching - Assume the missing data is within the threshold. Missing data
    does not count towards the number of times the metric is not within the threshold. ignore - Ignore the missing data.
    Maintains the current alarm state. missing - Missing data is treated as missing."""

    BREACHING = "breaching"
    NOT_BREACHING = "notBreaching"
    IGNORE = "ignore"
    MISSING = "missing"

    __str__ = str.__str__


TreatMissingDataOrStr: TypeAlias = Annotated[TreatMissingData | str, open_enum_validator(TreatMissingData)]
