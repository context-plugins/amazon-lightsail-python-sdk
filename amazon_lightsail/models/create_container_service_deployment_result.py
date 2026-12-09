from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service import ContainerService, ContainerServiceDict


class CreateContainerServiceDeploymentResult(SdkBaseModel):
    container_service: Optional[ContainerService] = Field(default=UNSET, alias="containerService")


class CreateContainerServiceDeploymentResultDict(TypedDict):
    container_service: NotRequired[ContainerServiceDict]
