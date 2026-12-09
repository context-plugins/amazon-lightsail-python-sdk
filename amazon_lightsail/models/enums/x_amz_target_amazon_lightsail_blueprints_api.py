from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailBlueprintsApi(str, Enum):
    LIGHTSAIL_20161128_GET_BLUEPRINTS = "Lightsail_20161128.GetBlueprints"

    __str__ = str.__str__


XAmzTargetAmazonLightsailBlueprintsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailBlueprintsApi | str, open_enum_validator(XAmzTargetAmazonLightsailBlueprintsApi)
]
