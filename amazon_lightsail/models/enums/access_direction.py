from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessDirection(str, Enum):
    """The access direction (inbound or outbound). Lightsail currently supports only inbound access direction."""

    INBOUND = "inbound"
    OUTBOUND = "outbound"

    __str__ = str.__str__


AccessDirectionOrStr: TypeAlias = Annotated[AccessDirection | str, open_enum_validator(AccessDirection)]
