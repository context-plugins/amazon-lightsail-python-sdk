from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateInstanceSnapshot(str, Enum):
    LIGHTSAIL_20161128_CREATE_INSTANCE_SNAPSHOT = "Lightsail_20161128.CreateInstanceSnapshot"

    __str__ = str.__str__


XAmzTargetCreateInstanceSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCreateInstanceSnapshot | str, open_enum_validator(XAmzTargetCreateInstanceSnapshot)
]
