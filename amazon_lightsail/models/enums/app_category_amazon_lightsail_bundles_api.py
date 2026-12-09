from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppCategoryAmazonLightsailBundlesApi(str, Enum):
    """Returns a list of bundles that are specific to Lightsail for Research. You must use this parameter to view
    Lightsail for Research bundles."""

    LF_R = "LfR"

    __str__ = str.__str__


AppCategoryAmazonLightsailBundlesApiOrStr: TypeAlias = Annotated[
    AppCategoryAmazonLightsailBundlesApi | str, open_enum_validator(AppCategoryAmazonLightsailBundlesApi)
]
