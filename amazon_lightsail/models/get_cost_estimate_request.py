from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class GetCostEstimateRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The resource name."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The cost estimate start time. Constraints: Specified in Coordinated Universal Time (UTC). Specified in the Unix
    time format. For example, if you want to use a start time of October 1, 2018, at 8 PM UTC, specify 1538424000 as the
    start time. You can convert a human-friendly time to Unix time format using a converter like Epoch converter."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The cost estimate end time. Constraints: Specified in Coordinated Universal Time (UTC). Specified in the Unix
    time format. For example, if you want to use an end time of October 1, 2018, at 9 PM UTC, specify 1538427600 as the
    end time. You can convert a human-friendly time to Unix time format using a converter like Epoch converter."""


class GetCostEstimateRequestDict(TypedDict):
    resource_name: str
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
