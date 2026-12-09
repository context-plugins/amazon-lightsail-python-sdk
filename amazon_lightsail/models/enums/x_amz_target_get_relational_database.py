from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabase(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE = "Lightsail_20161128.GetRelationalDatabase"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabase | str, open_enum_validator(XAmzTargetGetRelationalDatabase)
]
