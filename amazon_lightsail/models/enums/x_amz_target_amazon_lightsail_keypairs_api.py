from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailKeypairsApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_KEY_PAIR = "Lightsail_20161128.CreateKeyPair"

    __str__ = str.__str__


XAmzTargetAmazonLightsailKeypairsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailKeypairsApi | str, open_enum_validator(XAmzTargetAmazonLightsailKeypairsApi)
]
