from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedPlatform(str, Enum):
    LINUX_UNIX = "LINUX_UNIX"
    WINDOWS = "WINDOWS"

    __str__ = str.__str__


SupportedPlatformOrStr: TypeAlias = Annotated[SupportedPlatform | str, open_enum_validator(SupportedPlatform)]
