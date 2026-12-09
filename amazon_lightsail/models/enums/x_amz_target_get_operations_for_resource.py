from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOperationsForResource(str, Enum):
    LIGHTSAIL_20161128_GET_OPERATIONS_FOR_RESOURCE = "Lightsail_20161128.GetOperationsForResource"

    __str__ = str.__str__


XAmzTargetGetOperationsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetGetOperationsForResource | str, open_enum_validator(XAmzTargetGetOperationsForResource)
]
