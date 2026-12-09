from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDiskSnapshot(str, Enum):
    LIGHTSAIL_20161128_DELETE_DISK_SNAPSHOT = "Lightsail_20161128.DeleteDiskSnapshot"

    __str__ = str.__str__


XAmzTargetDeleteDiskSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDiskSnapshot | str, open_enum_validator(XAmzTargetDeleteDiskSnapshot)
]
