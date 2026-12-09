from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_partner_info import StatusPartnerInfoOrStr
from .enums.tier_name import TierNameOrStr


class PartnerInfo(SdkBaseModel):
    enrolled_at: RFC3339DateTime = Field(alias="enrolledAt")
    """The timestamp when the account was enrolled in the Lightsail partner program."""

    tier_name: Optional[TierNameOrStr] = Field(default=UNSET, alias="tierName")
    """The tier of the partner membership."""

    status: StatusPartnerInfoOrStr
    """The status of the partner membership. The following statuses are possible: Active – The membership is active, and
    the benefits of the current tier are available to the account. Suspended – The membership is suspended, and the
    benefits of the tier are not available to the account."""


class PartnerInfoDict(TypedDict):
    enrolled_at: RFC3339DateTime
    tier_name: NotRequired[TierNameOrStr]
    status: StatusPartnerInfoOrStr
