from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeAmazonLightsailLoadBalancersApi(str, Enum):
    """The IP address type for the load balancer. The possible values are ipv4 for IPv4 only, ipv6 for IPv6 only, and
    dualstack for IPv4 and IPv6. The default value is dualstack."""

    DUALSTACK = "dualstack"
    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeAmazonLightsailLoadBalancersApiOrStr: TypeAlias = Annotated[
    IpAddressTypeAmazonLightsailLoadBalancersApi | str,
    open_enum_validator(IpAddressTypeAmazonLightsailLoadBalancersApi),
]
