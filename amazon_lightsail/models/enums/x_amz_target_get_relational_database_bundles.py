from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRelationalDatabaseBundles(str, Enum):
    LIGHTSAIL_20161128_GET_RELATIONAL_DATABASE_BUNDLES = "Lightsail_20161128.GetRelationalDatabaseBundles"

    __str__ = str.__str__


XAmzTargetGetRelationalDatabaseBundlesOrStr: TypeAlias = Annotated[
    XAmzTargetGetRelationalDatabaseBundles | str, open_enum_validator(XAmzTargetGetRelationalDatabaseBundles)
]
