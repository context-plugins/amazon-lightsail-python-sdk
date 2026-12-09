from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetIpAddressType(str, Enum):
    LIGHTSAIL_20161128_SET_IP_ADDRESS_TYPE = "Lightsail_20161128.SetIpAddressType"

    __str__ = str.__str__


XAmzTargetSetIpAddressTypeOrStr: TypeAlias = Annotated[
    XAmzTargetSetIpAddressType | str, open_enum_validator(XAmzTargetSetIpAddressType)
]
