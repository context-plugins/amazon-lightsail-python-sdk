from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container import Container, ContainerDict
from .endpoint_request import EndpointRequest, EndpointRequestDict


class ContainerServiceDeploymentRequest(SdkBaseModel):
    containers: Optional[dict[str, Container]] = UNSET
    """An object that describes the configuration for the containers of the deployment."""

    public_endpoint: Optional[EndpointRequest] = Field(default=UNSET, alias="publicEndpoint")


class ContainerServiceDeploymentRequestDict(TypedDict):
    containers: NotRequired[dict[str, ContainerDict]]
    public_endpoint: NotRequired[EndpointRequestDict]
