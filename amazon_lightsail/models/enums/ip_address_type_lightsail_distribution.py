from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeLightsailDistribution(str, Enum):
    """The IP address type of the distribution. The possible values are ipv4 for IPv4 only, and dualstack for IPv4 and
    IPv6."""

    DUALSTACK = "dualstack"
    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeLightsailDistributionOrStr: TypeAlias = Annotated[
    IpAddressTypeLightsailDistribution | str, open_enum_validator(IpAddressTypeLightsailDistribution)
]
