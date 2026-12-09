from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDomain(str, Enum):
    LIGHTSAIL_20161128_DELETE_DOMAIN = "Lightsail_20161128.DeleteDomain"

    __str__ = str.__str__


XAmzTargetDeleteDomainOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDomain | str, open_enum_validator(XAmzTargetDeleteDomain)
]
