from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopRelationalDatabase(str, Enum):
    LIGHTSAIL_20161128_STOP_RELATIONAL_DATABASE = "Lightsail_20161128.StopRelationalDatabase"

    __str__ = str.__str__


XAmzTargetStopRelationalDatabaseOrStr: TypeAlias = Annotated[
    XAmzTargetStopRelationalDatabase | str, open_enum_validator(XAmzTargetStopRelationalDatabase)
]
