from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInstanceSnapshot(str, Enum):
    """The state the snapshot is in."""

    PENDING = "pending"
    ERROR = "error"
    AVAILABLE = "available"

    __str__ = str.__str__


StateInstanceSnapshotOrStr: TypeAlias = Annotated[
    StateInstanceSnapshot | str, open_enum_validator(StateInstanceSnapshot)
]
