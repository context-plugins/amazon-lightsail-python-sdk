from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonLightsailLoadBalancersApi(str, Enum):
    """The status of your load balancer. Valid values are below."""

    ACTIVE = "active"
    PROVISIONING = "provisioning"
    ACTIVE_IMPAIRED = "active_impaired"
    FAILED = "failed"
    UNKNOWN = "unknown"

    __str__ = str.__str__


StateAmazonLightsailLoadBalancersApiOrStr: TypeAlias = Annotated[
    StateAmazonLightsailLoadBalancersApi | str, open_enum_validator(StateAmazonLightsailLoadBalancersApi)
]
