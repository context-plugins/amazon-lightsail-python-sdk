from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCopySnapshot(str, Enum):
    LIGHTSAIL_20161128_COPY_SNAPSHOT = "Lightsail_20161128.CopySnapshot"

    __str__ = str.__str__


XAmzTargetCopySnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCopySnapshot | str, open_enum_validator(XAmzTargetCopySnapshot)
]
