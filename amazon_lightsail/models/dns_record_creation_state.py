from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class DnsRecordCreationState(SdkBaseModel):
    code: Optional[CodeOrStr] = UNSET
    """The status code for the automated DNS record creation. Following are the possible values: SUCCEEDED - The
    validation records were successfully added to the domain. STARTED - The automatic DNS record creation has started.
    FAILED - The validation records failed to be added to the domain."""

    message: Optional[str] = UNSET
    """The message that describes the reason for the status code."""


class DnsRecordCreationStateDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
