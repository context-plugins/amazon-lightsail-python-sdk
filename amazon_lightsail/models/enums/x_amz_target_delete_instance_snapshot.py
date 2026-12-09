from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInstanceSnapshot(str, Enum):
    LIGHTSAIL_20161128_DELETE_INSTANCE_SNAPSHOT = "Lightsail_20161128.DeleteInstanceSnapshot"

    __str__ = str.__str__


XAmzTargetDeleteInstanceSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInstanceSnapshot | str, open_enum_validator(XAmzTargetDeleteInstanceSnapshot)
]
