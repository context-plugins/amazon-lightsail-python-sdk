from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDisk(str, Enum):
    LIGHTSAIL_20161128_CREATE_DISK = "Lightsail_20161128.CreateDisk"

    __str__ = str.__str__


XAmzTargetCreateDiskOrStr: TypeAlias = Annotated[XAmzTargetCreateDisk | str, open_enum_validator(XAmzTargetCreateDisk)]
