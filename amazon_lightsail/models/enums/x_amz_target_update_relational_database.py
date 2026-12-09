from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRelationalDatabase(str, Enum):
    LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE = "Lightsail_20161128.UpdateRelationalDatabase"

    __str__ = str.__str__


XAmzTargetUpdateRelationalDatabaseOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRelationalDatabase | str, open_enum_validator(XAmzTargetUpdateRelationalDatabase)
]
