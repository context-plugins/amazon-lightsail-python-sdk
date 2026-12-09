from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailInstancesApi(str, Enum):
    LIGHTSAIL_20161128_ATTACH_INSTANCES_TO_LOAD_BALANCER = "Lightsail_20161128.AttachInstancesToLoadBalancer"

    __str__ = str.__str__


XAmzTargetAmazonLightsailInstancesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailInstancesApi | str, open_enum_validator(XAmzTargetAmazonLightsailInstancesApi)
]
