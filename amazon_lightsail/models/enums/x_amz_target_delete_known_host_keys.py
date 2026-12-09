from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteKnownHostKeys(str, Enum):
    LIGHTSAIL_20161128_DELETE_KNOWN_HOST_KEYS = "Lightsail_20161128.DeleteKnownHostKeys"

    __str__ = str.__str__


XAmzTargetDeleteKnownHostKeysOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteKnownHostKeys | str, open_enum_validator(XAmzTargetDeleteKnownHostKeys)
]
