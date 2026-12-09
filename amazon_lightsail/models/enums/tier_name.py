from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TierName(str, Enum):
    """The tier of the partner membership."""

    ESSENTIAL = "Essential"
    GROWTH = "Growth"
    ACCELERATE = "Accelerate"
    PREMIER = "Premier"

    __str__ = str.__str__


TierNameOrStr: TypeAlias = Annotated[TierName | str, open_enum_validator(TierName)]
