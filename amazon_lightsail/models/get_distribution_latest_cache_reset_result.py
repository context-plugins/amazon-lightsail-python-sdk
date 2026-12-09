from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetDistributionLatestCacheResetResult(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of the last cache reset."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    """The timestamp of the last cache reset (1479734909.17) in Unix time format."""


class GetDistributionLatestCacheResetResultDict(TypedDict):
    status: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
