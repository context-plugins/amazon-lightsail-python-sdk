from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDistribution(str, Enum):
    LIGHTSAIL_20161128_DELETE_DISTRIBUTION = "Lightsail_20161128.DeleteDistribution"

    __str__ = str.__str__


XAmzTargetDeleteDistributionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDistribution | str, open_enum_validator(XAmzTargetDeleteDistribution)
]
