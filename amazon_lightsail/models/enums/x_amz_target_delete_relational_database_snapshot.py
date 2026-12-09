from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRelationalDatabaseSnapshot(str, Enum):
    LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE_SNAPSHOT = "Lightsail_20161128.DeleteRelationalDatabaseSnapshot"

    __str__ = str.__str__


XAmzTargetDeleteRelationalDatabaseSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRelationalDatabaseSnapshot | str, open_enum_validator(XAmzTargetDeleteRelationalDatabaseSnapshot)
]
