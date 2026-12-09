from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_image import ContainerImage, ContainerImageDict


class RegisterContainerImageResult(SdkBaseModel):
    container_image: Optional[ContainerImage] = Field(default=UNSET, alias="containerImage")


class RegisterContainerImageResultDict(TypedDict):
    container_image: NotRequired[ContainerImageDict]
