from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Ports(str, Enum):
    HTTP = "HTTP"
    HTTPS = "HTTPS"
    TCP = "TCP"
    UDP = "UDP"

    __str__ = str.__str__


PortsOrStr: TypeAlias = Annotated[Ports | str, open_enum_validator(Ports)]
