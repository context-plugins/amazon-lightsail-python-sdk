from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGuiSessionAccessDetails(str, Enum):
    LIGHTSAIL_20161128_CREATE_GUI_SESSION_ACCESS_DETAILS = "Lightsail_20161128.CreateGUISessionAccessDetails"

    __str__ = str.__str__


XAmzTargetCreateGuiSessionAccessDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGuiSessionAccessDetails | str, open_enum_validator(XAmzTargetCreateGuiSessionAccessDetails)
]
