from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContainerServiceRegistryLogin(SdkBaseModel):
    username: Optional[str] = UNSET
    """The container service registry username to use to push container images to the container image registry of a
    Lightsail account."""

    password: Optional[str] = UNSET
    """The container service registry password to use to push container images to the container image registry of a
    Lightsail account"""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    """The timestamp of when the container image registry sign-in credentials expire. The log in credentials expire 12
    hours after they are created, at which point you will need to create a new set of log in credentials using the
    CreateContainerServiceRegistryLogin action."""

    registry: Optional[str] = UNSET
    """The address to use to push container images to the container image registry of a Lightsail account."""


class ContainerServiceRegistryLoginDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    expires_at: NotRequired[RFC3339DateTime]
    registry: NotRequired[str]
