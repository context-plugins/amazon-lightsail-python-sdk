from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_deployment import ContainerServiceDeployment, ContainerServiceDeploymentDict


class GetContainerServiceDeploymentsResult(SdkBaseModel):
    deployments: Optional[list[ContainerServiceDeployment]] = UNSET
    """An array of objects that describe deployments for a container service."""


class GetContainerServiceDeploymentsResultDict(TypedDict):
    deployments: NotRequired[list[ContainerServiceDeploymentDict]]
