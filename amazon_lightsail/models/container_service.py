from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container_service_deployment import ContainerServiceDeployment, ContainerServiceDeploymentDict
from .container_service_state_detail import ContainerServiceStateDetail, ContainerServiceStateDetailDict
from .enums.power import PowerOrStr
from .enums.resource_type_amazon_lightsail_container_services_api import (
    ResourceTypeAmazonLightsailContainerServicesApiOrStr,
)
from .enums.state_amazon_lightsail_container_services_api import StateAmazonLightsailContainerServicesApiOrStr
from .private_registry_access import PrivateRegistryAccess, PrivateRegistryAccessDict
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class ContainerService(SdkBaseModel):
    container_service_name: Optional[str] = Field(default=UNSET, alias="containerServiceName")
    """The name of the container service."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the container service."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the container service was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeAmazonLightsailContainerServicesApiOrStr] = Field(
        default=UNSET, alias="resourceType"
    )
    """The Lightsail resource type of the container service."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""

    power: Optional[PowerOrStr] = UNSET
    """The power specification of the container service. The power specifies the amount of RAM, the number of vCPUs, and
    the base price of the container service."""

    power_id: Optional[str] = Field(default=UNSET, alias="powerId")
    """The ID of the power of the container service."""

    state: Optional[StateAmazonLightsailContainerServicesApiOrStr] = UNSET
    """The current state of the container service. The following container service states are possible: PENDING - The
    container service is being created. READY - The container service is running but it does not have an active
    container deployment. DEPLOYING - The container service is launching a container deployment. RUNNING - The container
    service is running and it has an active container deployment. UPDATING - The container service capacity or its
    custom domains are being updated. DELETING - The container service is being deleted. DISABLED - The container
    service is disabled, and its active deploym"""

    state_detail: Optional[ContainerServiceStateDetail] = Field(default=UNSET, alias="stateDetail")
    scale: Optional[int] = UNSET
    """The scale specification of the container service. The scale specifies the allocated compute nodes of the
    container service."""

    current_deployment: Optional[ContainerServiceDeployment] = Field(default=UNSET, alias="currentDeployment")
    next_deployment: Optional[ContainerServiceDeployment] = Field(default=UNSET, alias="nextDeployment")
    is_disabled: Optional[bool] = Field(default=UNSET, alias="isDisabled")
    """A Boolean value indicating whether the container service is disabled."""

    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The principal ARN of the container service. The principal ARN can be used to create a trust relationship between
    your standard Amazon Web Services account and your Lightsail container service. This allows you to give your service
    permission to access resources in your standard Amazon Web Services account."""

    private_domain_name: Optional[str] = Field(default=UNSET, alias="privateDomainName")
    """The private domain name of the container service. The private domain name is accessible only by other resources
    within the default virtual private cloud (VPC) of your Lightsail account."""

    public_domain_names: Optional[dict[str, Any]] = Field(default=UNSET, alias="publicDomainNames")
    """The public domain name of the container service, such as example.com and www.example.com. You can specify up to
    four public domain names for a container service. The domain names that you specify are used when you create a
    deployment with a container configured as the public endpoint of your container service. If you don't specify public
    domain names, then you can use the default domain of the container service. You must create and validate an SSL/TLS
    certificate before you can use public domain names with your container service. Use the CreateCertificate action to
    create a certificate for the"""

    url: Optional[str] = UNSET
    """The publicly accessible URL of the container service. If no public endpoint is specified in the
    currentDeployment, this URL returns a 404 response."""

    private_registry_access: Optional[PrivateRegistryAccess] = Field(default=UNSET, alias="privateRegistryAccess")


class ContainerServiceDict(TypedDict):
    container_service_name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeAmazonLightsailContainerServicesApiOrStr]
    tags: NotRequired[list[TagModelDict]]
    power: NotRequired[PowerOrStr]
    power_id: NotRequired[str]
    state: NotRequired[StateAmazonLightsailContainerServicesApiOrStr]
    state_detail: NotRequired[ContainerServiceStateDetailDict]
    scale: NotRequired[int]
    current_deployment: NotRequired[ContainerServiceDeploymentDict]
    next_deployment: NotRequired[ContainerServiceDeploymentDict]
    is_disabled: NotRequired[bool]
    principal_arn: NotRequired[str]
    private_domain_name: NotRequired[str]
    public_domain_names: NotRequired[dict[str, Any]]
    url: NotRequired[str]
    private_registry_access: NotRequired[PrivateRegistryAccessDict]
