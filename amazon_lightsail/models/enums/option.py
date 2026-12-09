from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Option(str, Enum):
    """Specifies which cookies to forward to the distribution's origin for a cache behavior: all, none, or allow-list to
    forward only the cookies specified in the cookiesAllowList parameter."""

    NONE = "none"
    ALLOW_LIST = "allow-list"
    ALL = "all"

    __str__ = str.__str__


OptionOrStr: TypeAlias = Annotated[Option | str, open_enum_validator(Option)]
