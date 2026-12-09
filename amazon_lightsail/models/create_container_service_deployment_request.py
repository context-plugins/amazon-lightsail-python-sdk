from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container import Container, ContainerDict
from .endpoint_request import EndpointRequest, EndpointRequestDict


class CreateContainerServiceDeploymentRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service for which to create the deployment."""

    containers: Optional[dict[str, Container]] = UNSET
    """An object that describes the settings of the containers that will be launched on the container service."""

    public_endpoint: Optional[EndpointRequest] = Field(default=UNSET, alias="publicEndpoint")


class CreateContainerServiceDeploymentRequestDict(TypedDict):
    service_name: str
    containers: NotRequired[dict[str, ContainerDict]]
    public_endpoint: NotRequired[EndpointRequestDict]
