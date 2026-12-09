from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeCloudFormationStackRecordSourceInfo(str, Enum):
    """The Lightsail resource type (ExportSnapshotRecord)."""

    EXPORT_SNAPSHOT_RECORD = "ExportSnapshotRecord"

    __str__ = str.__str__


ResourceTypeCloudFormationStackRecordSourceInfoOrStr: TypeAlias = Annotated[
    ResourceTypeCloudFormationStackRecordSourceInfo | str,
    open_enum_validator(ResourceTypeCloudFormationStackRecordSourceInfo),
]
