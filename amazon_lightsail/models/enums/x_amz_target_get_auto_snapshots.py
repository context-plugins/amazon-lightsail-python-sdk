from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAutoSnapshots(str, Enum):
    LIGHTSAIL_20161128_GET_AUTO_SNAPSHOTS = "Lightsail_20161128.GetAutoSnapshots"

    __str__ = str.__str__


XAmzTargetGetAutoSnapshotsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAutoSnapshots | str, open_enum_validator(XAmzTargetGetAutoSnapshots)
]
