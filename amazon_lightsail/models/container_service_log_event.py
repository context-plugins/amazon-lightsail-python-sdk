from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContainerServiceLogEvent(SdkBaseModel):
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the container service log event was created."""

    message: Optional[str] = UNSET
    """The message of the container service log event."""


class ContainerServiceLogEventDict(TypedDict):
    created_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
