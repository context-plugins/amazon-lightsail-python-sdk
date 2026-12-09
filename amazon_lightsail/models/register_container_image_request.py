from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RegisterContainerImageRequest(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The name of the container service for which to register a container image."""

    label: str
    """The label for the container image when it's registered to the container service. Use a descriptive label that you
    can use to track the different versions of your registered container images. Use the GetContainerImages action to
    return the container images registered to a Lightsail container service. The label is the portion of the following
    image name example: :container-service-1..1 If the name of your container service is mycontainerservice, and the
    label that you specify is mystaticwebsite, then the name of the registered container image will be
    :mycontainerservice.mystaticwebsite.1. The nu"""

    digest: str
    """The digest of the container image to be registered."""


class RegisterContainerImageRequestDict(TypedDict):
    service_name: str
    label: str
    digest: str
