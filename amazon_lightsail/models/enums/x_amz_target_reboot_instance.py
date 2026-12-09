from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRebootInstance(str, Enum):
    LIGHTSAIL_20161128_REBOOT_INSTANCE = "Lightsail_20161128.RebootInstance"

    __str__ = str.__str__


XAmzTargetRebootInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetRebootInstance | str, open_enum_validator(XAmzTargetRebootInstance)
]
