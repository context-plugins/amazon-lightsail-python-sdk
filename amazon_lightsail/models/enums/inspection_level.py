from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InspectionLevel(str, Enum):
    """The inspection level of the bot control rule group. The following inspection levels are possible: COMMON –
    Detects a variety of bots that identify themselves, such as web scraping frameworks, search engines, and automated
    browsers. TARGETED – Includes the COMMON protections, and adds detection for sophisticated bots that don't identify
    themselves. This level uses rate limiting, CAPTCHA, and background browser challenges."""

    COMMON = "COMMON"
    TARGETED = "TARGETED"

    __str__ = str.__str__


InspectionLevelOrStr: TypeAlias = Annotated[InspectionLevel | str, open_enum_validator(InspectionLevel)]
