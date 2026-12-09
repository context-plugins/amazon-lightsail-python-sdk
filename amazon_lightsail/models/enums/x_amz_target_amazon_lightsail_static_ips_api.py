from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailStaticIpsApi(str, Enum):
    LIGHTSAIL_20161128_ATTACH_STATIC_IP = "Lightsail_20161128.AttachStaticIp"

    __str__ = str.__str__


XAmzTargetAmazonLightsailStaticIpsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailStaticIpsApi | str, open_enum_validator(XAmzTargetAmazonLightsailStaticIpsApi)
]
