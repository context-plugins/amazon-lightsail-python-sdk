from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolGetInstanceAccessDetailsRequest(str, Enum):
    """The protocol to use to connect to your instance. Defaults to ssh."""

    SSH = "ssh"
    RDP = "rdp"

    __str__ = str.__str__


ProtocolGetInstanceAccessDetailsRequestOrStr: TypeAlias = Annotated[
    ProtocolGetInstanceAccessDetailsRequest | str, open_enum_validator(ProtocolGetInstanceAccessDetailsRequest)
]
