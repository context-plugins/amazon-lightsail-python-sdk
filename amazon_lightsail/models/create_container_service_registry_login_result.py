from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_registry_login import ContainerServiceRegistryLogin, ContainerServiceRegistryLoginDict


class CreateContainerServiceRegistryLoginResult(SdkBaseModel):
    registry_login: Optional[ContainerServiceRegistryLogin] = Field(default=UNSET, alias="registryLogin")


class CreateContainerServiceRegistryLoginResultDict(TypedDict):
    registry_login: NotRequired[ContainerServiceRegistryLoginDict]
