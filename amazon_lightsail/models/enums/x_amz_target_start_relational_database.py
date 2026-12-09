from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartRelationalDatabase(str, Enum):
    LIGHTSAIL_20161128_START_RELATIONAL_DATABASE = "Lightsail_20161128.StartRelationalDatabase"

    __str__ = str.__str__


XAmzTargetStartRelationalDatabaseOrStr: TypeAlias = Annotated[
    XAmzTargetStartRelationalDatabase | str, open_enum_validator(XAmzTargetStartRelationalDatabase)
]
