from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstanceSnapshot(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOT = "Lightsail_20161128.GetInstanceSnapshot"

    __str__ = str.__str__


XAmzTargetGetInstanceSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstanceSnapshot | str, open_enum_validator(XAmzTargetGetInstanceSnapshot)
]
