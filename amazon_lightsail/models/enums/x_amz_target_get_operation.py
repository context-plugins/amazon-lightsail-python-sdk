from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOperation(str, Enum):
    LIGHTSAIL_20161128_GET_OPERATION = "Lightsail_20161128.GetOperation"

    __str__ = str.__str__


XAmzTargetGetOperationOrStr: TypeAlias = Annotated[
    XAmzTargetGetOperation | str, open_enum_validator(XAmzTargetGetOperation)
]
