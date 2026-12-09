from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailBundlesApi(str, Enum):
    LIGHTSAIL_20161128_GET_BUNDLES = "Lightsail_20161128.GetBundles"

    __str__ = str.__str__


XAmzTargetAmazonLightsailBundlesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailBundlesApi | str, open_enum_validator(XAmzTargetAmazonLightsailBundlesApi)
]
