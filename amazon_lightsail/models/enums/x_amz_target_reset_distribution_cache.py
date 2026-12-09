from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetResetDistributionCache(str, Enum):
    LIGHTSAIL_20161128_RESET_DISTRIBUTION_CACHE = "Lightsail_20161128.ResetDistributionCache"

    __str__ = str.__str__


XAmzTargetResetDistributionCacheOrStr: TypeAlias = Annotated[
    XAmzTargetResetDistributionCache | str, open_enum_validator(XAmzTargetResetDistributionCache)
]
