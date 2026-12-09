from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container import Container, ContainerDict
from .container_service_endpoint import ContainerServiceEndpoint, ContainerServiceEndpointDict
from .enums.state_container_service_deployment import StateContainerServiceDeploymentOrStr


class ContainerServiceDeployment(SdkBaseModel):
    version: Optional[int] = UNSET
    """The version number of the deployment."""

    state: Optional[StateContainerServiceDeploymentOrStr] = UNSET
    """The state of the deployment. A deployment can be in one of the following states: ACTIVATING - The deployment is
    being created. ACTIVE - The deployment was successfully created, and it's currently running on the container
    service. The container service can have only one deployment in an active state at a time. INACTIVE - The deployment
    was previously successfully created, but it is not currently running on the container service. FAILED - The
    deployment failed. Use the GetContainerLog action to view the log events for the containers in the deployment to try
    to determine the reason for the failur"""

    containers: Optional[dict[str, Container]] = UNSET
    """An object that describes the configuration for the containers of the deployment."""

    public_endpoint: Optional[ContainerServiceEndpoint] = Field(default=UNSET, alias="publicEndpoint")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the deployment was created."""


class ContainerServiceDeploymentDict(TypedDict):
    version: NotRequired[int]
    state: NotRequired[StateContainerServiceDeploymentOrStr]
    containers: NotRequired[dict[str, ContainerDict]]
    public_endpoint: NotRequired[ContainerServiceEndpointDict]
    created_at: NotRequired[RFC3339DateTime]
