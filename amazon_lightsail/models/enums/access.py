from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Access(str, Enum):
    """The access setting. The following access settings are available: allow - Allows access to the bucket and its
    objects. deny - Denies access to the bucket and its objects. Use this setting to remove access for a resource
    previously set to allow."""

    ALLOW = "allow"
    DENY = "deny"

    __str__ = str.__str__


AccessOrStr: TypeAlias = Annotated[Access | str, open_enum_validator(Access)]
