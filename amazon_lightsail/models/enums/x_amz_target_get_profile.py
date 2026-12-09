from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProfile(str, Enum):
    LIGHTSAIL_20161128_GET_PROFILE = "Lightsail_20161128.GetProfile"

    __str__ = str.__str__


XAmzTargetGetProfileOrStr: TypeAlias = Annotated[XAmzTargetGetProfile | str, open_enum_validator(XAmzTargetGetProfile)]
