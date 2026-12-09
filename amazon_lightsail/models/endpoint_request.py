from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_health_check_config import (
    ContainerServiceHealthCheckConfig,
    ContainerServiceHealthCheckConfigDict,
)


class EndpointRequest(SdkBaseModel):
    container_name: str = Field(alias="containerName")
    """The name of the container for the endpoint."""

    container_port: int = Field(alias="containerPort")
    """The port of the container to which traffic is forwarded to."""

    health_check: Optional[ContainerServiceHealthCheckConfig] = Field(default=UNSET, alias="healthCheck")


class EndpointRequestDict(TypedDict):
    container_name: str
    container_port: int
    health_check: NotRequired[ContainerServiceHealthCheckConfigDict]
