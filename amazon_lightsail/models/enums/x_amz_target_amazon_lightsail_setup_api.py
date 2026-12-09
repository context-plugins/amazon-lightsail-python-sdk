from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailSetupApi(str, Enum):
    LIGHTSAIL_20161128_GET_SETUP_HISTORY = "Lightsail_20161128.GetSetupHistory"

    __str__ = str.__str__


XAmzTargetAmazonLightsailSetupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailSetupApi | str, open_enum_validator(XAmzTargetAmazonLightsailSetupApi)
]
