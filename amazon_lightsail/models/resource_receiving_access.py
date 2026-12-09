from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceReceivingAccess(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Lightsail instance."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type (for example, Instance)."""


class ResourceReceivingAccessDict(TypedDict):
    name: NotRequired[str]
    resource_type: NotRequired[str]
