from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_direction import AccessDirectionOrStr
from .enums.access_type import AccessTypeOrStr
from .enums.protocol_amazon_lightsail_instances_api import ProtocolAmazonLightsailInstancesApiOrStr


class InstancePortInfo(SdkBaseModel):
    from_port: Optional[int] = Field(default=UNSET, alias="fromPort")
    """The first port in a range of open ports on an instance. Allowed ports: TCP and UDP - 0 to 65535 ICMP - The ICMP
    type for IPv4 addresses. For example, specify 8 as the fromPort (ICMP type), and -1 as the toPort (ICMP code), to
    enable ICMP Ping. For more information, see Control Messages on Wikipedia. ICMPv6 - The ICMP type for IPv6
    addresses. For example, specify 128 as the fromPort (ICMPv6 type), and 0 as toPort (ICMPv6 code). For more
    information, see Internet Control Message Protocol for IPv6."""

    to_port: Optional[int] = Field(default=UNSET, alias="toPort")
    """The last port in a range of open ports on an instance. Allowed ports: TCP and UDP - 0 to 65535 ICMP - The ICMP
    code for IPv4 addresses. For example, specify 8 as the fromPort (ICMP type), and -1 as the toPort (ICMP code), to
    enable ICMP Ping. For more information, see Control Messages on Wikipedia. ICMPv6 - The ICMP code for IPv6
    addresses. For example, specify 128 as the fromPort (ICMPv6 type), and 0 as toPort (ICMPv6 code). For more
    information, see Internet Control Message Protocol for IPv6."""

    protocol: Optional[ProtocolAmazonLightsailInstancesApiOrStr] = UNSET
    """The IP protocol name. The name can be one of the following: tcp - Transmission Control Protocol (TCP) provides
    reliable, ordered, and error-checked delivery of streamed data between applications running on hosts communicating
    by an IP network. If you have an application that doesn't require reliable data stream service, use UDP instead. all
    - All transport layer protocol types. For more general information, see Transport layer on Wikipedia. udp - With
    User Datagram Protocol (UDP), computer applications can send messages (or datagrams) to other hosts on an Internet
    Protocol (IP) network. Prior"""

    access_from: Optional[str] = Field(default=UNSET, alias="accessFrom")
    """The location from which access is allowed. For example, Anywhere (0.0.0.0/0), or Custom if a specific IP address
    or range of IP addresses is allowed."""

    access_type: Optional[AccessTypeOrStr] = Field(default=UNSET, alias="accessType")
    """The type of access (Public or Private)."""

    common_name: Optional[str] = Field(default=UNSET, alias="commonName")
    """The common name of the port information."""

    access_direction: Optional[AccessDirectionOrStr] = Field(default=UNSET, alias="accessDirection")
    """The access direction (inbound or outbound). Lightsail currently supports only inbound access direction."""

    cidrs: Optional[list[str]] = UNSET
    """The IPv4 address, or range of IPv4 addresses (in CIDR notation) that are allowed to connect to an instance
    through the ports, and the protocol. The ipv6Cidrs parameter lists the IPv6 addresses that are allowed to connect to
    an instance. For more information about CIDR block notation, see Classless Inter-Domain Routing on Wikipedia."""

    ipv6_cidrs: Optional[list[str]] = Field(default=UNSET, alias="ipv6Cidrs")
    """The IPv6 address, or range of IPv6 addresses (in CIDR notation) that are allowed to connect to an instance
    through the ports, and the protocol. Only devices with an IPv6 address can connect to an instance through IPv6;
    otherwise, IPv4 should be used. The cidrs parameter lists the IPv4 addresses that are allowed to connect to an
    instance. For more information about CIDR block notation, see Classless Inter-Domain Routing on Wikipedia."""

    cidr_list_aliases: Optional[list[str]] = Field(default=UNSET, alias="cidrListAliases")
    """An alias that defines access for a preconfigured range of IP addresses. The only alias currently supported is
    lightsail-connect, which allows IP addresses of the browser-based RDP/SSH client in the Lightsail console to connect
    to your instance."""


class InstancePortInfoDict(TypedDict):
    from_port: NotRequired[int]
    to_port: NotRequired[int]
    protocol: NotRequired[ProtocolAmazonLightsailInstancesApiOrStr]
    access_from: NotRequired[str]
    access_type: NotRequired[AccessTypeOrStr]
    common_name: NotRequired[str]
    access_direction: NotRequired[AccessDirectionOrStr]
    cidrs: NotRequired[list[str]]
    ipv6_cidrs: NotRequired[list[str]]
    cidr_list_aliases: NotRequired[list[str]]
