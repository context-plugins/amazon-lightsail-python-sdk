from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseSnapshot(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOT = "Lightsail_20161128.GetRelationalDatabaseSnapshot"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseSnapshot | str, open_enum_validator(XAmzTargetGetRelationalDatabaseSnapshot)
]
