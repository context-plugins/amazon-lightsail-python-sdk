from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseLogStreams(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_LOG_STREAMS = "Lightsail_20161128.GetRelationalDatabaseLogStreams"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseLogStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseLogStreams | str, open_enum_validator(XAmzTargetGetRelationalDatabaseLogStreams)
]
