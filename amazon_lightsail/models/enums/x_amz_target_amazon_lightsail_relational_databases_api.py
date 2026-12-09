from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailRelationalDatabasesApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_RELATIONAL_DATABASE = "Lightsail_20161128.CreateRelationalDatabase"

    __str__ = str.__str__


XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailRelationalDatabasesApi | str,
    open_enum_validator(XAmzTargetAmazonLightsailRelationalDatabasesApi),
]
