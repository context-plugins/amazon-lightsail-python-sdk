from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonLightsailLoadBalancersApi(str, Enum):
    """The protocol you have enabled for your load balancer. Valid values are below. You can't just have HTTP_HTTPS, but
    you can have just HTTP."""

    HTTP_HTTPS = "HTTP_HTTPS"
    HTTP = "HTTP"

    __str__ = str.__str__


ProtocolAmazonLightsailLoadBalancersApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonLightsailLoadBalancersApi | str, open_enum_validator(ProtocolAmazonLightsailLoadBalancersApi)
]
