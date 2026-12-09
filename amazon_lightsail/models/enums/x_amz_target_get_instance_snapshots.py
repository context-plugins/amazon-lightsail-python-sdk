from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstanceSnapshots(str, Enum):
    LIGHTSAIL_20161128_GET_INSTANCE_SNAPSHOTS = "Lightsail_20161128.GetInstanceSnapshots"

    __str__ = str.__str__


XAmzTargetGetInstanceSnapshotsOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstanceSnapshots | str, open_enum_validator(XAmzTargetGetInstanceSnapshots)
]
