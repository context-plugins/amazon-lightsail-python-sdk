from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_create_gui_session_access_details_result import StatusCreateGuiSessionAccessDetailsResultOrStr
from .session import Session, SessionDict


class CreateGuiSessionAccessDetailsResult(SdkBaseModel):
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The resource name."""

    status: Optional[StatusCreateGuiSessionAccessDetailsResultOrStr] = UNSET
    """The status of the operation."""

    percentage_complete: Optional[int] = Field(default=UNSET, alias="percentageComplete")
    """The percentage of completion for the operation."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason the operation failed."""

    sessions: Optional[list[Session]] = UNSET
    """Returns information about the specified Amazon DCV GUI session."""


class CreateGuiSessionAccessDetailsResultDict(TypedDict):
    resource_name: NotRequired[str]
    status: NotRequired[StatusCreateGuiSessionAccessDetailsResultOrStr]
    percentage_complete: NotRequired[int]
    failure_reason: NotRequired[str]
    sessions: NotRequired[list[SessionDict]]
