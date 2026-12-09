from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseMetricData(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_METRIC_DATA = "Lightsail_20161128.GetRelationalDatabaseMetricData"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseMetricData | str, open_enum_validator(XAmzTargetGetRelationalDatabaseMetricData)
]
