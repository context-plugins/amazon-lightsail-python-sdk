from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDiskFromSnapshot(str, Enum):
    LIGHTSAIL_20161128_CREATE_DISK_FROM_SNAPSHOT = "Lightsail_20161128.CreateDiskFromSnapshot"

    __str__ = str.__str__


XAmzTargetCreateDiskFromSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDiskFromSnapshot | str, open_enum_validator(XAmzTargetCreateDiskFromSnapshot)
]
