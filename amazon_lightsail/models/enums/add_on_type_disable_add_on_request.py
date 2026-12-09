from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddOnTypeDisableAddOnRequest(str, Enum):
    """The add-on type to disable."""

    AUTO_SNAPSHOT = "AutoSnapshot"
    STOP_INSTANCE_ON_IDLE = "StopInstanceOnIdle"

    __str__ = str.__str__


AddOnTypeDisableAddOnRequestOrStr: TypeAlias = Annotated[
    AddOnTypeDisableAddOnRequest | str, open_enum_validator(AddOnTypeDisableAddOnRequest)
]
