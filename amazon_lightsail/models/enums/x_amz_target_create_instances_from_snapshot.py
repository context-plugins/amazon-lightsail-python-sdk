from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateInstancesFromSnapshot(str, Enum):
    LIGHTSAIL_20161128_CREATE_INSTANCES_FROM_SNAPSHOT = "Lightsail_20161128.CreateInstancesFromSnapshot"

    __str__ = str.__str__


XAmzTargetCreateInstancesFromSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCreateInstancesFromSnapshot | str, open_enum_validator(XAmzTargetCreateInstancesFromSnapshot)
]
