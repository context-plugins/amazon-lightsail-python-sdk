from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDisk(str, Enum):
    LIGHTSAIL_20161128_GET_DISK = "Lightsail_20161128.GetDisk"

    __str__ = str.__str__


XAmzTargetGetDiskOrStr: TypeAlias = Annotated[XAmzTargetGetDisk | str, open_enum_validator(XAmzTargetGetDisk)]
