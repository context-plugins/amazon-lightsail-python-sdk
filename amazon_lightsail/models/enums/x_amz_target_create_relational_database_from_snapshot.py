from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateRelationalDatabaseFromSnapshot(str, Enum):
    LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE_FROM_SNAPSHOT = "Lightsail_20161128.CreateRelationalDatabaseFromSnapshot"

    __str__ = str.__str__


XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCreateRelationalDatabaseFromSnapshot | str,
    open_enum_validator(XAmzTargetCreateRelationalDatabaseFromSnapshot),
]
