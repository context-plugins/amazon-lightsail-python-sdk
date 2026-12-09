from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetContainerImagesRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service for which to return registered container images."""


class GetContainerImagesRequestDict(TypedDict):
    service_name: str
