from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolInstanceAccessDetails(str, Enum):
    """The protocol for these Amazon Lightsail instance access details."""

    SSH = "ssh"
    RDP = "rdp"

    __str__ = str.__str__


ProtocolInstanceAccessDetailsOrStr: TypeAlias = Annotated[
    ProtocolInstanceAccessDetails | str, open_enum_validator(ProtocolInstanceAccessDetails)
]
