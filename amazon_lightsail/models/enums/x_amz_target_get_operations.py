from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOperations(str, Enum):
    LIGHTSAIL_20161128_GET_OPERATIONS = "Lightsail_20161128.GetOperations"

    __str__ = str.__str__


XAmzTargetGetOperationsOrStr: TypeAlias = Annotated[
    XAmzTargetGetOperations | str, open_enum_validator(XAmzTargetGetOperations)
]
