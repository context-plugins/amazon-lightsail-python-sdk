from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_event import LogEvent, LogEventDict


class GetRelationalDatabaseLogEventsResult(SdkBaseModel):
    resource_log_events: Optional[list[LogEvent]] = Field(default=UNSET, alias="resourceLogEvents")
    """An object describing the result of your get relational database log events request."""

    next_backward_token: Optional[str] = Field(default=UNSET, alias="nextBackwardToken")
    """A token used for advancing to the previous page of results from your get relational database log events
    request."""

    next_forward_token: Optional[str] = Field(default=UNSET, alias="nextForwardToken")
    """A token used for advancing to the next page of results from your get relational database log events request."""


class GetRelationalDatabaseLogEventsResultDict(TypedDict):
    resource_log_events: NotRequired[list[LogEventDict]]
    next_backward_token: NotRequired[str]
    next_forward_token: NotRequired[str]
