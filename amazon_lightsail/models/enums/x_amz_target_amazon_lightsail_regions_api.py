from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailRegionsApi(str, Enum):
    LIGHTSAIL_20161128_GET_REGIONS = "Lightsail_20161128.GetRegions"

    __str__ = str.__str__


XAmzTargetAmazonLightsailRegionsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailRegionsApi | str, open_enum_validator(XAmzTargetAmazonLightsailRegionsApi)
]
