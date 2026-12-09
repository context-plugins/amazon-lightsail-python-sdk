from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerServiceEcrImagePullerRole(SdkBaseModel):
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """A Boolean value that indicates whether the role is activated."""

    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The Amazon Resource Name (ARN) of the role, if it is activated."""


class ContainerServiceEcrImagePullerRoleDict(TypedDict):
    is_active: NotRequired[bool]
    principal_arn: NotRequired[str]
