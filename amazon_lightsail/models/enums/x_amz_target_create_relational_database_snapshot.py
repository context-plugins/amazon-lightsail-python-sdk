from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateRelationalDatabaseSnapshot(str, Enum):
    LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_SNAPSHOT = "Lightsail_20161128.CreateRelationalDatabaseSnapshot"

    __str__ = str.__str__


XAmzTargetCreateRelationalDatabaseSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCreateRelationalDatabaseSnapshot | str, open_enum_validator(XAmzTargetCreateRelationalDatabaseSnapshot)
]
