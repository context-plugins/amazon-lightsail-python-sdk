from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_ecr_image_puller_role import (
    ContainerServiceEcrImagePullerRole,
    ContainerServiceEcrImagePullerRoleDict,
)


class PrivateRegistryAccess(SdkBaseModel):
    ecr_image_puller_role: Optional[ContainerServiceEcrImagePullerRole] = Field(
        default=UNSET, alias="ecrImagePullerRole"
    )


class PrivateRegistryAccessDict(TypedDict):
    ecr_image_puller_role: NotRequired[ContainerServiceEcrImagePullerRoleDict]
