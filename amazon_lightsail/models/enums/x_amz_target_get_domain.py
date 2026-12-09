from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDomain(str, Enum):
    LIGHTSAIL_20161128_GET_DOMAIN = "Lightsail_20161128.GetDomain"

    __str__ = str.__str__


XAmzTargetGetDomainOrStr: TypeAlias = Annotated[XAmzTargetGetDomain | str, open_enum_validator(XAmzTargetGetDomain)]
