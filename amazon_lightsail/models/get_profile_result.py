from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.profile_type import ProfileTypeOrStr
from .partner_info import PartnerInfo, PartnerInfoDict


class GetProfileResult(SdkBaseModel):
    profile_type: ProfileTypeOrStr = Field(alias="profileType")
    """The type of the profile. The following profile types are possible: Lightsailor – The account is not enrolled in
    the Lightsail partner program. LightsailPartner – The account is enrolled in the Lightsail partner program."""

    partner: Optional[PartnerInfo] = UNSET


class GetProfileResultDict(TypedDict):
    profile_type: ProfileTypeOrStr
    partner: NotRequired[PartnerInfoDict]
