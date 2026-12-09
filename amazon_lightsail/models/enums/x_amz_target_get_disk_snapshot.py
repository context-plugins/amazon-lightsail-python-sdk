from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDiskSnapshot(str, Enum):
    LIGHTSAIL_20161128_GET_DISK_SNAPSHOT = "Lightsail_20161128.GetDiskSnapshot"

    __str__ = str.__str__


XAmzTargetGetDiskSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetGetDiskSnapshot | str, open_enum_validator(XAmzTargetGetDiskSnapshot)
]
