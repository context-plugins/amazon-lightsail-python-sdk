from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRelationalDatabaseParameters(str, Enum):
    LIGHTSAIL_20161128_UPDATE_RELATIONAL_DATABASE_PARAMETERS = "Lightsail_20161128.UpdateRelationalDatabaseParameters"

    __str__ = str.__str__


XAmzTargetUpdateRelationalDatabaseParametersOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRelationalDatabaseParameters | str,
    open_enum_validator(XAmzTargetUpdateRelationalDatabaseParameters),
]
