from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoMountStatus(str, Enum):
    """The status of automatically mounting a storage disk to a virtual computer. This parameter only applies to
    Lightsail for Research resources."""

    FAILED = "Failed"
    PENDING = "Pending"
    MOUNTED = "Mounted"
    NOT_MOUNTED = "NotMounted"

    __str__ = str.__str__


AutoMountStatusOrStr: TypeAlias = Annotated[AutoMountStatus | str, open_enum_validator(AutoMountStatus)]
