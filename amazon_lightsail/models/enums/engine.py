from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Engine(str, Enum):
    """The database software of the database blueprint (for example, MySQL)."""

    MYSQL = "mysql"

    __str__ = str.__str__


EngineOrStr: TypeAlias = Annotated[Engine | str, open_enum_validator(Engine)]
