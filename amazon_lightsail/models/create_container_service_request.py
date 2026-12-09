from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_deployment_request import (
    ContainerServiceDeploymentRequest,
    ContainerServiceDeploymentRequestDict,
)
from .enums.power_create_container_service_request import PowerCreateContainerServiceRequestOrStr
from .private_registry_access_request import PrivateRegistryAccessRequest, PrivateRegistryAccessRequestDict
from .tag_model import TagModel, TagModelDict


class CreateContainerServiceRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name for the container service. The name that you specify for your container service will make up part of its
    default domain. The default domain of a container service is typically https://...cs.amazonlightsail.com. If the
    name of your container service is container-service-1, and it's located in the US East (Ohio) Amazon Web Services
    Region (us-east-2), then the domain for your container service will be like the following example:
    https://container-service-1.ur4EXAMPLE2uq.us-east-2.cs.amazonlightsail.com The following are the requirements for
    container service names: Must be unique within"""

    power: PowerCreateContainerServiceRequestOrStr
    """The power specification for the container service. The power specifies the amount of memory, vCPUs, and base
    monthly cost of each node of the container service. The power and scale of a container service makes up its
    configured capacity. To determine the monthly price of your container service, multiply the base price of the power
    with the scale (the number of nodes) of the service. Use the GetContainerServicePowers action to get a list of power
    options that you can specify using this parameter, and their base monthly cost."""

    scale: int
    """The scale specification for the container service. The scale specifies the allocated compute nodes of the
    container service. The power and scale of a container service makes up its configured capacity. To determine the
    monthly price of your container service, multiply the base price of the power with the scale (the number of nodes)
    of the service."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the container service during create. Use the TagResource action to tag
    a resource after it's created. For more information about tags in Lightsail, see the Amazon Lightsail Developer
    Guide."""

    public_domain_names: Optional[dict[str, Any]] = Field(default=UNSET, alias="publicDomainNames")
    """The public domain names to use with the container service, such as example.com and www.example.com. You can
    specify up to four public domain names for a container service. The domain names that you specify are used when you
    create a deployment with a container configured as the public endpoint of your container service. If you don't
    specify public domain names, then you can use the default domain of the container service. You must create and
    validate an SSL/TLS certificate before you can use public domain names with your container service. Use the
    CreateCertificate action to create a certifica"""

    deployment: Optional[ContainerServiceDeploymentRequest] = UNSET
    private_registry_access: Optional[PrivateRegistryAccessRequest] = Field(
        default=UNSET, alias="privateRegistryAccess"
    )


class CreateContainerServiceRequestDict(TypedDict):
    service_name: str
    power: PowerCreateContainerServiceRequestOrStr
    scale: int
    tags: NotRequired[list[TagModelDict]]
    public_domain_names: NotRequired[dict[str, Any]]
    deployment: NotRequired[ContainerServiceDeploymentRequestDict]
    private_registry_access: NotRequired[PrivateRegistryAccessRequestDict]
