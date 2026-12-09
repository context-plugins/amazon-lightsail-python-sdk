from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailTagsApi(str, Enum):
    LIGHTSAIL_20161128_TAG_RESOURCE = "Lightsail_20161128.TagResource"

    __str__ = str.__str__


XAmzTargetAmazonLightsailTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailTagsApi | str, open_enum_validator(XAmzTargetAmazonLightsailTagsApi)
]
