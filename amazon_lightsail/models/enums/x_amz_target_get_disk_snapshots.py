from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDiskSnapshots(str, Enum):
    LIGHTSAIL_20161128_GET_DISK_SNAPSHOTS = "Lightsail_20161128.GetDiskSnapshots"

    __str__ = str.__str__


XAmzTargetGetDiskSnapshotsOrStr: TypeAlias = Annotated[
    XAmzTargetGetDiskSnapshots | str, open_enum_validator(XAmzTargetGetDiskSnapshots)
]
