from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDistributionBundle(str, Enum):
    LIGHTSAIL_20161128_UPDATE_DISTRIBUTION_BUNDLE = "Lightsail_20161128.UpdateDistributionBundle"

    __str__ = str.__str__


XAmzTargetUpdateDistributionBundleOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDistributionBundle | str, open_enum_validator(XAmzTargetUpdateDistributionBundle)
]
