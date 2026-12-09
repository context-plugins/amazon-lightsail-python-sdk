from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDomainEntry(str, Enum):
    LIGHTSAIL_20161128_DELETE_DOMAIN_ENTRY = "Lightsail_20161128.DeleteDomainEntry"

    __str__ = str.__str__


XAmzTargetDeleteDomainEntryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDomainEntry | str, open_enum_validator(XAmzTargetDeleteDomainEntry)
]
