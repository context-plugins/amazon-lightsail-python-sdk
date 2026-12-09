from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDisk(str, Enum):
    LIGHTSAIL_20161128_DELETE_DISK = "Lightsail_20161128.DeleteDisk"

    __str__ = str.__str__


XAmzTargetDeleteDiskOrStr: TypeAlias = Annotated[XAmzTargetDeleteDisk | str, open_enum_validator(XAmzTargetDeleteDisk)]
