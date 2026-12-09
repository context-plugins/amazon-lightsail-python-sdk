from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUnpeerVpc(str, Enum):
    LIGHTSAIL_20161128_UNPEER_VPC = "Lightsail_20161128.UnpeerVpc"

    __str__ = str.__str__


XAmzTargetUnpeerVpcOrStr: TypeAlias = Annotated[XAmzTargetUnpeerVpc | str, open_enum_validator(XAmzTargetUnpeerVpc)]
