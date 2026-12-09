from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateExportSnapshotRecord(str, Enum):
    """The state of the export snapshot record."""

    STARTED = "Started"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"

    __str__ = str.__str__


StateExportSnapshotRecordOrStr: TypeAlias = Annotated[
    StateExportSnapshotRecord | str, open_enum_validator(StateExportSnapshotRecord)
]
