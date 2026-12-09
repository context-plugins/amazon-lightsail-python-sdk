from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContactMethods(str, Enum):
    LIGHTSAIL_20161128_GET_CONTACT_METHODS = "Lightsail_20161128.GetContactMethods"

    __str__ = str.__str__


XAmzTargetGetContactMethodsOrStr: TypeAlias = Annotated[
    XAmzTargetGetContactMethods | str, open_enum_validator(XAmzTargetGetContactMethods)
]
