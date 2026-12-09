from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInstancePortState(str, Enum):
    """Specifies whether the instance port is open or closed. The port state for Lightsail instances is always open."""

    OPEN = "open"
    CLOSED = "closed"

    __str__ = str.__str__


StateInstancePortStateOrStr: TypeAlias = Annotated[
    StateInstancePortState | str, open_enum_validator(StateInstancePortState)
]
