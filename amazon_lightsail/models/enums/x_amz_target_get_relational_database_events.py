from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseEvents(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_EVENTS = "Lightsail_20161128.GetRelationalDatabaseEvents"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseEventsOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseEvents | str, open_enum_validator(XAmzTargetGetRelationalDatabaseEvents)
]
