from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeAmazonLightsailDistributionsApi(str, Enum):
    """The IP address type that the distribution uses when connecting to the origin. The possible values are ipv4 for
    IPv4 only, ipv6 for IPv6 only, and dualstack for IPv4 and IPv6."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeAmazonLightsailDistributionsApiOrStr: TypeAlias = Annotated[
    IpAddressTypeAmazonLightsailDistributionsApi | str,
    open_enum_validator(IpAddressTypeAmazonLightsailDistributionsApi),
]
