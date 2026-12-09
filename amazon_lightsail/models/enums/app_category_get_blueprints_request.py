from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppCategoryGetBlueprintsRequest(str, Enum):
    """Returns a list of blueprints that are specific to Lightsail for Research. You must use this parameter to view
    Lightsail for Research blueprints."""

    LF_R = "LfR"

    __str__ = str.__str__


AppCategoryGetBlueprintsRequestOrStr: TypeAlias = Annotated[
    AppCategoryGetBlueprintsRequest | str, open_enum_validator(AppCategoryGetBlueprintsRequest)
]
