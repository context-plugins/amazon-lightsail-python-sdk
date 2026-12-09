from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteContactMethod(str, Enum):
    LIGHTSAIL_20161128_DELETE_CONTACT_METHOD = "Lightsail_20161128.DeleteContactMethod"

    __str__ = str.__str__


XAmzTargetDeleteContactMethodOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteContactMethod | str, open_enum_validator(XAmzTargetDeleteContactMethod)
]
