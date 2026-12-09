from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDistributions(str, Enum):
    LIGHTSAIL_20161128_GET_DISTRIBUTIONS = "Lightsail_20161128.GetDistributions"

    __str__ = str.__str__


XAmzTargetGetDistributionsOrStr: TypeAlias = Annotated[
    XAmzTargetGetDistributions | str, open_enum_validator(XAmzTargetGetDistributions)
]
