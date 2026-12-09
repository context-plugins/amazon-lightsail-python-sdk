from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetKeyPairs(str, Enum):
    LIGHTSAIL_20161128_GET_KEY_PAIRS = "Lightsail_20161128.GetKeyPairs"

    __str__ = str.__str__


XAmzTargetGetKeyPairsOrStr: TypeAlias = Annotated[
    XAmzTargetGetKeyPairs | str, open_enum_validator(XAmzTargetGetKeyPairs)
]
