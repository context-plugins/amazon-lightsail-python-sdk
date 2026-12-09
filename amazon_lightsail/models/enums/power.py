from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Power(str, Enum):
    """The power specification of the container service. The power specifies the amount of RAM, the number of vCPUs, and
    the base price of the container service."""

    NANO = "nano"
    MICRO = "micro"
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"
    XLARGE = "xlarge"

    __str__ = str.__str__


PowerOrStr: TypeAlias = Annotated[Power | str, open_enum_validator(Power)]
