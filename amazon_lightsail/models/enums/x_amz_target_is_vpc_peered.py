from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetIsVpcPeered(str, Enum):
    LIGHTSAIL_20161128_IS_VPC_PEERED = "Lightsail_20161128.IsVpcPeered"

    __str__ = str.__str__


XAmzTargetIsVpcPeeredOrStr: TypeAlias = Annotated[
    XAmzTargetIsVpcPeered | str, open_enum_validator(XAmzTargetIsVpcPeered)
]
