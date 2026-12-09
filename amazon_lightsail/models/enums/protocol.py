from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Protocol(str, Enum):
    """The protocol of the contact method, such as email or SMS (text messaging)."""

    EMAIL = "Email"
    SMS = "SMS"

    __str__ = str.__str__


ProtocolOrStr: TypeAlias = Annotated[Protocol | str, open_enum_validator(Protocol)]
