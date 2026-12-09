from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDomains(str, Enum):
    LIGHTSAIL_20161128_GET_DOMAINS = "Lightsail_20161128.GetDomains"

    __str__ = str.__str__


XAmzTargetGetDomainsOrStr: TypeAlias = Annotated[XAmzTargetGetDomains | str, open_enum_validator(XAmzTargetGetDomains)]
