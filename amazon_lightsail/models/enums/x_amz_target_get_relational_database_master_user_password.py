from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseMasterUserPassword(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_MASTER_USER_PASSWORD = "Lightsail_20161128.GetRelationalDatabaseMasterUserPassword"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseMasterUserPassword | str,
    open_enum_validator(XAmzTargetGetRelationalDatabaseMasterUserPassword),
]
