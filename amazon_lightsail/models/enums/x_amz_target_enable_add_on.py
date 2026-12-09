from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableAddOn(str, Enum):
    LIGHTSAIL_20161128_ENABLE_ADD_ON = "Lightsail_20161128.EnableAddOn"

    __str__ = str.__str__


XAmzTargetEnableAddOnOrStr: TypeAlias = Annotated[
    XAmzTargetEnableAddOn | str, open_enum_validator(XAmzTargetEnableAddOn)
]
