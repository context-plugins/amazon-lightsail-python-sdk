from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BehaviorCacheBehaviorPerPath(str, Enum):
    """The cache behavior for the specified path. You can specify one of the following per-path cache behaviors: cache -
    This behavior caches the specified path. dont-cache - This behavior doesn't cache the specified path."""

    DONT_CACHE = "dont-cache"
    CACHE = "cache"

    __str__ = str.__str__


BehaviorCacheBehaviorPerPathOrStr: TypeAlias = Annotated[
    BehaviorCacheBehaviorPerPath | str, open_enum_validator(BehaviorCacheBehaviorPerPath)
]
