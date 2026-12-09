from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDistributionBundles(str, Enum):
    LIGHTSAIL_20161128_GET_DISTRIBUTION_BUNDLES = "Lightsail_20161128.GetDistributionBundles"

    __str__ = str.__str__


XAmzTargetGetDistributionBundlesOrStr: TypeAlias = Annotated[
    XAmzTargetGetDistributionBundles | str, open_enum_validator(XAmzTargetGetDistributionBundles)
]
