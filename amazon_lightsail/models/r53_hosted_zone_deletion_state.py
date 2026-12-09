from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_r53_hosted_zone_deletion_state import CodeR53HostedZoneDeletionStateOrStr


class R53HostedZoneDeletionState(SdkBaseModel):
    code: Optional[CodeR53HostedZoneDeletionStateOrStr] = UNSET
    """The status code for the deletion state. Following are the possible values: SUCCEEDED - The hosted zone was
    successfully deleted. PENDING - The hosted zone deletion is in progress. FAILED - The hosted zone deletion failed.
    STARTED - The hosted zone deletion started."""

    message: Optional[str] = UNSET
    """The message that describes the reason for the status code."""


class R53HostedZoneDeletionStateDict(TypedDict):
    code: NotRequired[CodeR53HostedZoneDeletionStateOrStr]
    message: NotRequired[str]
