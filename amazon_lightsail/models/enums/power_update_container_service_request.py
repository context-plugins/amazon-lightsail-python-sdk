from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PowerUpdateContainerServiceRequest(str, Enum):
    """The power for the container service. The power specifies the amount of memory, vCPUs, and base monthly cost of
    each node of the container service. The power and scale of a container service makes up its configured capacity. To
    determine the monthly price of your container service, multiply the base price of the power with the scale (the
    number of nodes) of the service. Use the GetContainerServicePowers action to view the specifications of each power
    option."""

    NANO = "nano"
    MICRO = "micro"
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"
    XLARGE = "xlarge"

    __str__ = str.__str__


PowerUpdateContainerServiceRequestOrStr: TypeAlias = Annotated[
    PowerUpdateContainerServiceRequest | str, open_enum_validator(PowerUpdateContainerServiceRequest)
]
