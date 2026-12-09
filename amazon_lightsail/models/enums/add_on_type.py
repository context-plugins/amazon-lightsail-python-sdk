from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddOnType(str, Enum):
    """The add-on type."""

    AUTO_SNAPSHOT = "AutoSnapshot"
    STOP_INSTANCE_ON_IDLE = "StopInstanceOnIdle"

    __str__ = str.__str__


AddOnTypeOrStr: TypeAlias = Annotated[AddOnType | str, open_enum_validator(AddOnType)]
