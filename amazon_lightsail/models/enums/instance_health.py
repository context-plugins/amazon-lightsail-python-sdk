from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceHealth(str, Enum):
    """Describes the overall instance health. Valid values are below."""

    INITIAL = "initial"
    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"
    UNUSED = "unused"
    DRAINING = "draining"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


InstanceHealthOrStr: TypeAlias = Annotated[InstanceHealth | str, open_enum_validator(InstanceHealth)]
