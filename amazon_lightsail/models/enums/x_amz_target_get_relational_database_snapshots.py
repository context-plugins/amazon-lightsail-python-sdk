from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseSnapshots(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_SNAPSHOTS = "Lightsail_20161128.GetRelationalDatabaseSnapshots"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseSnapshotsOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseSnapshots | str, open_enum_validator(XAmzTargetGetRelationalDatabaseSnapshots)
]
