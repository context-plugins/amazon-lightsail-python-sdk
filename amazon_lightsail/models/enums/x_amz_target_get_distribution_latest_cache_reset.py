from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDistributionLatestCacheReset(str, Enum):
    LIGHTSAIL_20161128_GET_DISTRIBUTION_LATEST_CACHE_RESET = "Lightsail_20161128.GetDistributionLatestCacheReset"

    __str__ = str.__str__


XAmzTargetGetDistributionLatestCacheResetOrStr: TypeAlias = Annotated[
    XAmzTargetGetDistributionLatestCacheReset | str, open_enum_validator(XAmzTargetGetDistributionLatestCacheReset)
]
