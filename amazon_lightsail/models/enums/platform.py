from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Platform(str, Enum):
    """The operating system platform (either Linux/Unix-based or Windows Server-based) of the blueprint."""

    LINUX_UNIX = "LINUX_UNIX"
    WINDOWS = "WINDOWS"

    __str__ = str.__str__


PlatformOrStr: TypeAlias = Annotated[Platform | str, open_enum_validator(Platform)]
