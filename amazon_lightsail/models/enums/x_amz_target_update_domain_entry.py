from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDomainEntry(str, Enum):
    LIGHTSAIL_20161128_UPDATE_DOMAIN_ENTRY = "Lightsail_20161128.UpdateDomainEntry"

    __str__ = str.__str__


XAmzTargetUpdateDomainEntryOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDomainEntry | str, open_enum_validator(XAmzTargetUpdateDomainEntry)
]
