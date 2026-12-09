from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PowerCreateContainerServiceRequest(str, Enum):
    """The power specification for the container service. The power specifies the amount of memory, vCPUs, and base
    monthly cost of each node of the container service. The power and scale of a container service makes up its
    configured capacity. To determine the monthly price of your container service, multiply the base price of the power
    with the scale (the number of nodes) of the service. Use the GetContainerServicePowers action to get a list of power
    options that you can specify using this parameter, and their base monthly cost."""

    NANO = "nano"
    MICRO = "micro"
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"
    XLARGE = "xlarge"

    __str__ = str.__str__


PowerCreateContainerServiceRequestOrStr: TypeAlias = Annotated[
    PowerCreateContainerServiceRequest | str, open_enum_validator(PowerCreateContainerServiceRequest)
]
