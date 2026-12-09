from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRelationalDatabase(str, Enum):
    LIGHTSAIL_20161128_DELETE_RELATIONAL_DATABASE = "Lightsail_20161128.DeleteRelationalDatabase"

    __str__ = str.__str__


XAmzTargetDeleteRelationalDatabaseOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRelationalDatabase | str, open_enum_validator(XAmzTargetDeleteRelationalDatabase)
]
