from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailDomainsApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_DOMAIN = "Lightsail_20161128.CreateDomain"

    __str__ = str.__str__


XAmzTargetAmazonLightsailDomainsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailDomainsApi | str, open_enum_validator(XAmzTargetAmazonLightsailDomainsApi)
]
