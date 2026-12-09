from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabases(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASES = "Lightsail_20161128.GetRelationalDatabases"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabasesOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabases | str, open_enum_validator(XAmzTargetGetRelationalDatabases)
]
