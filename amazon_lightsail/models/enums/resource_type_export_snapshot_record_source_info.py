from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeExportSnapshotRecordSourceInfo(str, Enum):
    """The Lightsail resource type (InstanceSnapshot or DiskSnapshot)."""

    INSTANCE_SNAPSHOT = "InstanceSnapshot"
    DISK_SNAPSHOT = "DiskSnapshot"

    __str__ = str.__str__


ResourceTypeExportSnapshotRecordSourceInfoOrStr: TypeAlias = Annotated[
    ResourceTypeExportSnapshotRecordSourceInfo | str, open_enum_validator(ResourceTypeExportSnapshotRecordSourceInfo)
]
