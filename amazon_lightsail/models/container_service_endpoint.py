from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_health_check_config import (
    ContainerServiceHealthCheckConfig,
    ContainerServiceHealthCheckConfigDict,
)


class ContainerServiceEndpoint(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The name of the container entry of the deployment that the endpoint configuration applies to."""

    container_port: Optional[int] = Field(default=UNSET, alias="containerPort")
    """The port of the specified container to which traffic is forwarded to."""

    health_check: Optional[ContainerServiceHealthCheckConfig] = Field(default=UNSET, alias="healthCheck")


class ContainerServiceEndpointDict(TypedDict):
    container_name: NotRequired[str]
    container_port: NotRequired[int]
    health_check: NotRequired[ContainerServiceHealthCheckConfigDict]
