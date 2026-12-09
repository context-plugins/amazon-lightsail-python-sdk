from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseBlueprints(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BLUEPRINTS = "Lightsail_20161128.GetRelationalDatabaseBlueprints"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseBlueprintsOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseBlueprints | str, open_enum_validator(XAmzTargetGetRelationalDatabaseBlueprints)
]
