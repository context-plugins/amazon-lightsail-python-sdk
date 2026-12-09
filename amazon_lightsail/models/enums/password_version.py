from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PasswordVersion(str, Enum):
    """The password version to return. Specifying CURRENT or PREVIOUS returns the current or previous passwords
    respectively. Specifying PENDING returns the newest version of the password that will rotate to CURRENT. After the
    PENDING password rotates to CURRENT, the PENDING password is no longer available. Default: CURRENT"""

    CURRENT = "CURRENT"
    PREVIOUS = "PREVIOUS"
    PENDING = "PENDING"

    __str__ = str.__str__


PasswordVersionOrStr: TypeAlias = Annotated[PasswordVersion | str, open_enum_validator(PasswordVersion)]
