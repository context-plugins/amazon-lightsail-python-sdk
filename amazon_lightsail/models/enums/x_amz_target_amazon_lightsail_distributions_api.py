from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailDistributionsApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_DISTRIBUTION = "Lightsail_20161128.CreateDistribution"

    __str__ = str.__str__


XAmzTargetAmazonLightsailDistributionsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailDistributionsApi | str, open_enum_validator(XAmzTargetAmazonLightsailDistributionsApi)
]
