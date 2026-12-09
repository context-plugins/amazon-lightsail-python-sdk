from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAutoSnapshot(str, Enum):
    LIGHTSAIL_20161128_DELETE_AUTO_SNAPSHOT = "Lightsail_20161128.DeleteAutoSnapshot"

    __str__ = str.__str__


XAmzTargetDeleteAutoSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAutoSnapshot | str, open_enum_validator(XAmzTargetDeleteAutoSnapshot)
]
