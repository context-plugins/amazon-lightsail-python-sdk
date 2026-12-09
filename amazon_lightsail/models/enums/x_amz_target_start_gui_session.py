from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartGuiSession(str, Enum):
    LIGHTSAIL_20161128_START_GUI_SESSION = "Lightsail_20161128.StartGUISession"

    __str__ = str.__str__


XAmzTargetStartGuiSessionOrStr: TypeAlias = Annotated[
    XAmzTargetStartGuiSession | str, open_enum_validator(XAmzTargetStartGuiSession)
]
