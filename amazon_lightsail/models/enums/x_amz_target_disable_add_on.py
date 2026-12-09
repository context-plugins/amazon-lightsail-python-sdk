from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableAddOn(str, Enum):
    LIGHTSAIL_20161128_DISABLE_ADD_ON = "Lightsail_20161128.DisableAddOn"

    __str__ = str.__str__


XAmzTargetDisableAddOnOrStr: TypeAlias = Annotated[
    XAmzTargetDisableAddOn | str, open_enum_validator(XAmzTargetDisableAddOn)
]
