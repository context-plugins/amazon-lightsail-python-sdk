from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateDiskSnapshot(str, Enum):
    """The status of the disk snapshot operation."""

    PENDING = "pending"
    COMPLETED = "completed"
    ERROR = "error"
    UNKNOWN = "unknown"

    __str__ = str.__str__


StateDiskSnapshotOrStr: TypeAlias = Annotated[StateDiskSnapshot | str, open_enum_validator(StateDiskSnapshot)]
