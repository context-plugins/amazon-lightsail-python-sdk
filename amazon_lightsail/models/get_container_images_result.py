from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_image import ContainerImage, ContainerImageDict


class GetContainerImagesResult(SdkBaseModel):
    container_images: Optional[list[ContainerImage]] = Field(default=UNSET, alias="containerImages")
    """An array of objects that describe container images that are registered to the container service."""


class GetContainerImagesResultDict(TypedDict):
    container_images: NotRequired[list[ContainerImageDict]]
