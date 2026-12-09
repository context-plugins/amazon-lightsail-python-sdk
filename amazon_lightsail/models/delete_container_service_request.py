from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteContainerServiceRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service to delete."""


class DeleteContainerServiceRequestDict(TypedDict):
    service_name: str
