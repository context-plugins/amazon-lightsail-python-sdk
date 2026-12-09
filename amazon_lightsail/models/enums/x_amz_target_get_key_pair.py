from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetKeyPair(str, Enum):
    LIGHTSAIL_20161128_GET_KEY_PAIR = "Lightsail_20161128.GetKeyPair"

    __str__ = str.__str__


XAmzTargetGetKeyPairOrStr: TypeAlias = Annotated[XAmzTargetGetKeyPair | str, open_enum_validator(XAmzTargetGetKeyPair)]
