from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopGuiSession(str, Enum):
    LIGHTSAIL_20161128_STOP_GUI_SESSION = "Lightsail_20161128.StopGUISession"

    __str__ = str.__str__


XAmzTargetStopGuiSessionOrStr: TypeAlias = Annotated[
    XAmzTargetStopGuiSession | str, open_enum_validator(XAmzTargetStopGuiSession)
]
