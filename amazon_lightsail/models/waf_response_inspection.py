from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WafResponseInspection(SdkBaseModel):
    success_codes: Optional[list[int]] = Field(default=UNSET, alias="successCodes")
    """The HTTP status codes that indicate a successful attempt (for example, 200). Constraints: Must contain from 1 to
    10 status codes. Each status code must be from 0 to 999. Can't contain a status code that is also in
    failureCodes."""

    failure_codes: Optional[list[int]] = Field(default=UNSET, alias="failureCodes")
    """The HTTP status codes that indicate a failed attempt (for example, 401). Constraints: Must contain from 1 to 10
    status codes. Each status code must be from 0 to 999. Can't contain a status code that is also in successCodes."""


class WafResponseInspectionDict(TypedDict):
    success_codes: NotRequired[list[int]]
    failure_codes: NotRequired[list[int]]
