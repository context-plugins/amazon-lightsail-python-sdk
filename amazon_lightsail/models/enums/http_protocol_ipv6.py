from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpProtocolIpv6(str, Enum):
    """Indicates whether the IPv6 endpoint for the instance metadata service is enabled or disabled."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpProtocolIpv6OrStr: TypeAlias = Annotated[HttpProtocolIpv6 | str, open_enum_validator(HttpProtocolIpv6)]
