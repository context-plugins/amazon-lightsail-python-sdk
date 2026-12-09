from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RelationalDatabaseEvent(SdkBaseModel):
    resource: Optional[str] = UNSET
    """The database that the database event relates to."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the database event was created."""

    message: Optional[str] = UNSET
    """The message of the database event."""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="eventCategories")
    """The category that the database event belongs to."""


class RelationalDatabaseEventDict(TypedDict):
    resource: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
    event_categories: NotRequired[list[str]]
