from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContainerImage(SdkBaseModel):
    image: Optional[str] = UNSET
    """The name of the container image."""

    digest: Optional[str] = UNSET
    """The digest of the container image."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the container image was created."""


class ContainerImageDict(TypedDict):
    image: NotRequired[str]
    digest: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
