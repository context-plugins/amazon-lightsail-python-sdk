from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.power_update_container_service_request import PowerUpdateContainerServiceRequestOrStr
from .private_registry_access_request import PrivateRegistryAccessRequest, PrivateRegistryAccessRequestDict


class UpdateContainerServiceRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service to update."""

    power: Optional[PowerUpdateContainerServiceRequestOrStr] = UNSET
    """The power for the container service. The power specifies the amount of memory, vCPUs, and base monthly cost of
    each node of the container service. The power and scale of a container service makes up its configured capacity. To
    determine the monthly price of your container service, multiply the base price of the power with the scale (the
    number of nodes) of the service. Use the GetContainerServicePowers action to view the specifications of each power
    option."""

    scale: Optional[int] = UNSET
    """The scale for the container service. The scale specifies the allocated compute nodes of the container service.
    The power and scale of a container service makes up its configured capacity. To determine the monthly price of your
    container service, multiply the base price of the power with the scale (the number of nodes) of the service."""

    is_disabled: Optional[bool] = Field(default=UNSET, alias="isDisabled")
    """A Boolean value to indicate whether the container service is disabled."""

    public_domain_names: Optional[dict[str, Any]] = Field(default=UNSET, alias="publicDomainNames")
    """The public domain names to use with the container service, such as example.com and www.example.com. You can
    specify up to four public domain names for a container service. The domain names that you specify are used when you
    create a deployment with a container configured as the public endpoint of your container service. If you don't
    specify public domain names, then you can use the default domain of the container service. You must create and
    validate an SSL/TLS certificate before you can use public domain names with your container service. Use the
    CreateCertificate action to create a certifica"""

    private_registry_access: Optional[PrivateRegistryAccessRequest] = Field(
        default=UNSET, alias="privateRegistryAccess"
    )


class UpdateContainerServiceRequestDict(TypedDict):
    service_name: str
    power: NotRequired[PowerUpdateContainerServiceRequestOrStr]
    scale: NotRequired[int]
    is_disabled: NotRequired[bool]
    public_domain_names: NotRequired[dict[str, Any]]
    private_registry_access: NotRequired[PrivateRegistryAccessRequestDict]
