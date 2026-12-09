from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_lightsail_domains_api import CodeAmazonLightsailDomainsApiOrStr


class NameServersUpdateState(SdkBaseModel):
    code: Optional[CodeAmazonLightsailDomainsApiOrStr] = UNSET
    """The status code for the name servers update. Following are the possible values: SUCCEEDED - The name server
    records were successfully updated. PENDING - The name server record update is in progress. FAILED - The name server
    record update failed. STARTED - The automatic name server record update started."""

    message: Optional[str] = UNSET
    """The message that describes the reason for the status code."""


class NameServersUpdateStateDict(TypedDict):
    code: NotRequired[CodeAmazonLightsailDomainsApiOrStr]
    message: NotRequired[str]
