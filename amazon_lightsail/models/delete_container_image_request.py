from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteContainerImageRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service for which to delete a registered container image."""

    image: str
    """The name of the container image to delete from the container service. Use the GetContainerImages action to get
    the name of the container images that are registered to a container service. Container images sourced from your
    Lightsail container service, that are registered and stored on your service, start with a colon (:). For example,
    :container-service-1.mystaticwebsite.1. Container images sourced from a public registry like Docker Hub don't start
    with a colon. For example, nginx:latest or nginx."""


class DeleteContainerImageRequestDict(TypedDict):
    service_name: str
    image: str
