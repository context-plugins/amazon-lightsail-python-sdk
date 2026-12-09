from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TimePeriod(SdkBaseModel):
    start: Optional[RFC3339DateTime] = UNSET
    """The beginning of the time period. The start date is inclusive. For example, if start is 2017-01-01, Lightsail for
    Research retrieves cost and usage data starting at 2017-01-01 up to the end date. The start date must be equal to or
    no later than the current date to avoid a validation error."""

    end: Optional[RFC3339DateTime] = UNSET
    """The end of the time period. The end date is exclusive. For example, if end is 2017-05-01, Lightsail for Research
    retrieves cost and usage data from the start date up to, but not including, 2017-05-01."""


class TimePeriodDict(TypedDict):
    start: NotRequired[RFC3339DateTime]
    end: NotRequired[RFC3339DateTime]
