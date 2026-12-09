from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetActiveNames(str, Enum):
    LIGHTSAIL_20161128_GET_ACTIVE_NAMES = "Lightsail_20161128.GetActiveNames"

    __str__ = str.__str__


XAmzTargetGetActiveNamesOrStr: TypeAlias = Annotated[
    XAmzTargetGetActiveNames | str, open_enum_validator(XAmzTargetGetActiveNames)
]
