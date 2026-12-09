from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDisks(str, Enum):
    LIGHTSAIL_20161128_GET_DISKS = "Lightsail_20161128.GetDisks"

    __str__ = str.__str__


XAmzTargetGetDisksOrStr: TypeAlias = Annotated[XAmzTargetGetDisks | str, open_enum_validator(XAmzTargetGetDisks)]
