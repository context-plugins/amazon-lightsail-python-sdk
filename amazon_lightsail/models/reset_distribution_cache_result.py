from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .operation import Operation, OperationDict


class ResetDistributionCacheResult(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of the reset cache request."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    """The timestamp of the reset cache request (1479734909.17) in Unix time format."""

    operation: Optional[Operation] = UNSET


class ResetDistributionCacheResultDict(TypedDict):
    status: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    operation: NotRequired[OperationDict]
