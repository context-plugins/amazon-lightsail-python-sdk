from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PortInfoSource(str, Enum):
    """The port configuration to use for the new Amazon EC2 instance. The following configuration options are available:
    DEFAULT - Use the default firewall settings from the Lightsail instance blueprint. If this is specified, then IPv4
    and IPv6 will be configured for the new instance that is created in Amazon EC2. INSTANCE - Use the configured
    firewall settings from the source Lightsail instance. If this is specified, the new instance that is created in
    Amazon EC2 will be configured to match the configuration of the source Lightsail instance. For example, if the
    source instance is configured for dual"""

    DEFAULT = "DEFAULT"
    INSTANCE = "INSTANCE"
    NONE = "NONE"
    CLOSED = "CLOSED"

    __str__ = str.__str__


PortInfoSourceOrStr: TypeAlias = Annotated[PortInfoSource | str, open_enum_validator(PortInfoSource)]
