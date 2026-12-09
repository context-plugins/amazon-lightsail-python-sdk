from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.inspection_level import InspectionLevelOrStr


class WafBotControlConfig(SdkBaseModel):
    inspection_level: Optional[InspectionLevelOrStr] = Field(default=UNSET, alias="inspectionLevel")
    """The inspection level of the bot control rule group. The following inspection levels are possible: COMMON –
    Detects a variety of bots that identify themselves, such as web scraping frameworks, search engines, and automated
    browsers. TARGETED – Includes the COMMON protections, and adds detection for sophisticated bots that don't identify
    themselves. This level uses rate limiting, CAPTCHA, and background browser challenges."""


class WafBotControlConfigDict(TypedDict):
    inspection_level: NotRequired[InspectionLevelOrStr]
