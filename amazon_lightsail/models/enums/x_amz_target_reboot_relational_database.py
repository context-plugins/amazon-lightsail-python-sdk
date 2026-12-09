from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRebootRelationalDatabase(str, Enum):
    LIGHTSAIL_20161128_REBOOT_RELATIONAL_DATABASE = "Lightsail_20161128.RebootRelationalDatabase"

    __str__ = str.__str__


XAmzTargetRebootRelationalDatabaseOrStr: TypeAlias = Annotated[
    XAmzTargetRebootRelationalDatabase | str, open_enum_validator(XAmzTargetRebootRelationalDatabase)
]
