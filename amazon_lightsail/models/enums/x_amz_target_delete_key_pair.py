from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteKeyPair(str, Enum):
    LIGHTSAIL_20161128_DELETE_KEY_PAIR = "Lightsail_20161128.DeleteKeyPair"

    __str__ = str.__str__


XAmzTargetDeleteKeyPairOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteKeyPair | str, open_enum_validator(XAmzTargetDeleteKeyPair)
]
