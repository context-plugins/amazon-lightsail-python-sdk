from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_setup_history import StatusSetupHistoryOrStr
from .setup_execution_details import SetupExecutionDetails, SetupExecutionDetailsDict
from .setup_history_resource import SetupHistoryResource, SetupHistoryResourceDict
from .setup_request import SetupRequest, SetupRequestDict


class SetupHistory(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="operationId")
    """A GUID that's used to identify the operation."""

    request: Optional[SetupRequest] = UNSET
    resource: Optional[SetupHistoryResource] = UNSET
    execution_details: Optional[list[SetupExecutionDetails]] = Field(default=UNSET, alias="executionDetails")
    """Describes the full details of the request."""

    status: Optional[StatusSetupHistoryOrStr] = UNSET
    """The status of the request."""


class SetupHistoryDict(TypedDict):
    operation_id: NotRequired[str]
    request: NotRequired[SetupRequestDict]
    resource: NotRequired[SetupHistoryResourceDict]
    execution_details: NotRequired[list[SetupExecutionDetailsDict]]
    status: NotRequired[StatusSetupHistoryOrStr]
