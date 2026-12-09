from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetExportSnapshotRecords(str, Enum):
    LIGHTSAIL_20161128_GET_EXPORT_SNAPSHOT_RECORDS = "Lightsail_20161128.GetExportSnapshotRecords"

    __str__ = str.__str__


XAmzTargetGetExportSnapshotRecordsOrStr: TypeAlias = Annotated[
    XAmzTargetGetExportSnapshotRecords | str, open_enum_validator(XAmzTargetGetExportSnapshotRecords)
]
