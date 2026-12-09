from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_service_ecr_image_puller_role_request import (
    ContainerServiceEcrImagePullerRoleRequest,
    ContainerServiceEcrImagePullerRoleRequestDict,
)


class PrivateRegistryAccessRequest(SdkBaseModel):
    ecr_image_puller_role: Optional[ContainerServiceEcrImagePullerRoleRequest] = Field(
        default=UNSET, alias="ecrImagePullerRole"
    )


class PrivateRegistryAccessRequestDict(TypedDict):
    ecr_image_puller_role: NotRequired[ContainerServiceEcrImagePullerRoleRequestDict]
