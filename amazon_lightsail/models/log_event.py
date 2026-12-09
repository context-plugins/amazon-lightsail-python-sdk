from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LogEvent(SdkBaseModel):
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the database log event was created."""

    message: Optional[str] = UNSET
    """The message of the database log event."""


class LogEventDict(TypedDict):
    created_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
