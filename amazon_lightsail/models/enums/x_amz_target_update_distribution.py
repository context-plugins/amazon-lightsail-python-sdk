from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDistribution(str, Enum):
    LIGHTSAIL_20161128_UPDATE_DISTRIBUTION = "Lightsail_20161128.UpdateDistribution"

    __str__ = str.__str__


XAmzTargetUpdateDistributionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDistribution | str, open_enum_validator(XAmzTargetUpdateDistribution)
]
