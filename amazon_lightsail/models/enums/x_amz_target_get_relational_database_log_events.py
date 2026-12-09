from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseLogEvents(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_EVENTS = "Lightsail_20161128.GetRelationalDatabaseLogEvents"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseLogEventsOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseLogEvents | str, open_enum_validator(XAmzTargetGetRelationalDatabaseLogEvents)
]
