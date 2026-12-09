from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDiskSnapshot(str, Enum):
    LIGHTSAIL_20161128_CREATE_DISK_SNAPSHOT = "Lightsail_20161128.CreateDiskSnapshot"

    __str__ = str.__str__


XAmzTargetCreateDiskSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDiskSnapshot | str, open_enum_validator(XAmzTargetCreateDiskSnapshot)
]
