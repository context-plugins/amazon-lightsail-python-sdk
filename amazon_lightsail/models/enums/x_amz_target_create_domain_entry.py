from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDomainEntry(str, Enum):
    LIGHTSAIL_20161128_CREATE_DOMAIN_ENTRY = "Lightsail_20161128.CreateDomainEntry"

    __str__ = str.__str__


XAmzTargetCreateDomainEntryOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDomainEntry | str, open_enum_validator(XAmzTargetCreateDomainEntry)
]
