from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerServiceEcrImagePullerRoleRequest(SdkBaseModel):
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """A Boolean value that indicates whether to activate the role."""


class ContainerServiceEcrImagePullerRoleRequestDict(TypedDict):
    is_active: NotRequired[bool]
