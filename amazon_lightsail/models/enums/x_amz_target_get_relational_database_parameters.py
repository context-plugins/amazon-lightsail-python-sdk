from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseParameters(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_PARAMETERS = "Lightsail_20161128.GetRelationalDatabaseParameters"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseParametersOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseParameters | str, open_enum_validator(XAmzTargetGetRelationalDatabaseParameters)
]
