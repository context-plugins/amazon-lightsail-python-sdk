from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptionHeaderObject(str, Enum):
    """The headers that you want your distribution to forward to your origin and base caching on. You can configure your
    distribution to do one of the following: all - Forward all headers to your origin. none - Forward only the default
    headers. allow-list - Forward only the headers you specify using the headersAllowList parameter."""

    NONE = "none"
    ALLOW_LIST = "allow-list"
    ALL = "all"

    __str__ = str.__str__


OptionHeaderObjectOrStr: TypeAlias = Annotated[OptionHeaderObject | str, open_enum_validator(OptionHeaderObject)]
