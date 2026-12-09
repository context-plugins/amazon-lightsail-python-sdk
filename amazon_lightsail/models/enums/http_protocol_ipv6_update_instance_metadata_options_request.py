from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpProtocolIpv6UpdateInstanceMetadataOptionsRequest(str, Enum):
    """Enables or disables the IPv6 endpoint for the instance metadata service. This setting applies only when the HTTP
    metadata endpoint is enabled. This parameter is available only for instances in the Europe (Stockholm) Amazon Web
    Services Region (eu-north-1)."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpProtocolIpv6UpdateInstanceMetadataOptionsRequestOrStr: TypeAlias = Annotated[
    HttpProtocolIpv6UpdateInstanceMetadataOptionsRequest | str,
    open_enum_validator(HttpProtocolIpv6UpdateInstanceMetadataOptionsRequest),
]
