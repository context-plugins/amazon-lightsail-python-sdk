from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppCategory(str, Enum):
    """Virtual computer blueprints that are supported by Lightsail for Research. This parameter only applies to
    Lightsail for Research resources."""

    LF_R = "LfR"

    __str__ = str.__str__


AppCategoryOrStr: TypeAlias = Annotated[AppCategory | str, open_enum_validator(AppCategory)]
