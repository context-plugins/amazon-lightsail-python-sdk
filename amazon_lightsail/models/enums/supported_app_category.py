from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedAppCategory(str, Enum):
    LF_R = "LfR"

    __str__ = str.__str__


SupportedAppCategoryOrStr: TypeAlias = Annotated[SupportedAppCategory | str, open_enum_validator(SupportedAppCategory)]
