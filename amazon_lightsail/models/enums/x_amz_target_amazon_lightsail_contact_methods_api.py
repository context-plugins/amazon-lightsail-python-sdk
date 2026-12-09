from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailContactMethodsApi(str, Enum):
    LIGHTSAIL_20161128_CREATE_CONTACT_METHOD = "Lightsail_20161128.CreateContactMethod"

    __str__ = str.__str__


XAmzTargetAmazonLightsailContactMethodsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailContactMethodsApi | str, open_enum_validator(XAmzTargetAmazonLightsailContactMethodsApi)
]
