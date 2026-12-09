from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonLightsailInstancesApi(str, Enum):
    """The IP protocol name. The name can be one of the following: tcp - Transmission Control Protocol (TCP) provides
    reliable, ordered, and error-checked delivery of streamed data between applications running on hosts communicating
    by an IP network. If you have an application that doesn't require reliable data stream service, use UDP instead. all
    - All transport layer protocol types. For more general information, see Transport layer on Wikipedia. udp - With
    User Datagram Protocol (UDP), computer applications can send messages (or datagrams) to other hosts on an Internet
    Protocol (IP) network. Prior"""

    TCP = "tcp"
    ALL = "all"
    UDP = "udp"
    ICMP = "icmp"
    ICMPV6 = "icmpv6"

    __str__ = str.__str__


ProtocolAmazonLightsailInstancesApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonLightsailInstancesApi | str, open_enum_validator(ProtocolAmazonLightsailInstancesApi)
]
