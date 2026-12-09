from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetachDisk(str, Enum):
    LIGHTSAIL_20161128_DETACH_DISK = "Lightsail_20161128.DetachDisk"

    __str__ = str.__str__


XAmzTargetDetachDiskOrStr: TypeAlias = Annotated[XAmzTargetDetachDisk | str, open_enum_validator(XAmzTargetDetachDisk)]
