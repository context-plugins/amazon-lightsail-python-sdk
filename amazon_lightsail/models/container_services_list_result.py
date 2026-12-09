from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service import ContainerService, ContainerServiceDict


class ContainerServicesListResult(SdkBaseModel):
    container_services: Optional[list[ContainerService]] = Field(default=UNSET, alias="containerServices")
    """An array of objects that describe one or more container services."""


class ContainerServicesListResultDict(TypedDict):
    container_services: NotRequired[list[ContainerServiceDict]]
