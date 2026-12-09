from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonLightsailContainerServicesApi(str, Enum):
    """The current state of the container service. The following container service states are possible: PENDING - The
    container service is being created. READY - The container service is running but it does not have an active
    container deployment. DEPLOYING - The container service is launching a container deployment. RUNNING - The container
    service is running and it has an active container deployment. UPDATING - The container service capacity or its
    custom domains are being updated. DELETING - The container service is being deleted. DISABLED - The container
    service is disabled, and its active deploym"""

    PENDING = "PENDING"
    READY = "READY"
    RUNNING = "RUNNING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    DISABLED = "DISABLED"
    DEPLOYING = "DEPLOYING"

    __str__ = str.__str__


StateAmazonLightsailContainerServicesApiOrStr: TypeAlias = Annotated[
    StateAmazonLightsailContainerServicesApi | str, open_enum_validator(StateAmazonLightsailContainerServicesApi)
]
