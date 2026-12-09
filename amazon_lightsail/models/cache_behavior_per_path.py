from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.behavior_cache_behavior_per_path import BehaviorCacheBehaviorPerPathOrStr


class CacheBehaviorPerPath(SdkBaseModel):
    path: Optional[str] = UNSET
    """The path to a directory or file to cached, or not cache. Use an asterisk symbol to specify wildcard directories
    (path/to/assets/*), and file types (*.html, *jpg, *js). Directories and file paths are case-sensitive. Examples:
    Specify the following to cache all files in the document root of an Apache web server running on a Lightsail
    instance. var/www/html/ Specify the following file to cache only the index page in the document root of an Apache
    web server. var/www/html/index.html Specify the following to cache only the .html files in the document root of an
    Apache web server. var/www/html/*.htm"""

    behavior: Optional[BehaviorCacheBehaviorPerPathOrStr] = UNSET
    """The cache behavior for the specified path. You can specify one of the following per-path cache behaviors: cache -
    This behavior caches the specified path. dont-cache - This behavior doesn't cache the specified path."""


class CacheBehaviorPerPathDict(TypedDict):
    path: NotRequired[str]
    behavior: NotRequired[BehaviorCacheBehaviorPerPathOrStr]
