from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cookie_object import CookieObject, CookieObjectDict
from .header_object import HeaderObject, HeaderObjectDict
from .query_string_object import QueryStringObject, QueryStringObjectDict


class CacheSettings(SdkBaseModel):
    default_ttl: Optional[int] = Field(default=UNSET, alias="defaultTTL")
    """The default amount of time that objects stay in the distribution's cache before the distribution forwards another
    request to the origin to determine whether the content has been updated. The value specified applies only when the
    origin does not add HTTP headers such as Cache-Control max-age, Cache-Control s-maxage, and Expires to objects."""

    minimum_ttl: Optional[int] = Field(default=UNSET, alias="minimumTTL")
    """The minimum amount of time that objects stay in the distribution's cache before the distribution forwards another
    request to the origin to determine whether the object has been updated. A value of 0 must be specified for
    minimumTTL if the distribution is configured to forward all headers to the origin."""

    maximum_ttl: Optional[int] = Field(default=UNSET, alias="maximumTTL")
    """The maximum amount of time that objects stay in the distribution's cache before the distribution forwards another
    request to the origin to determine whether the object has been updated. The value specified applies only when the
    origin adds HTTP headers such as Cache-Control max-age, Cache-Control s-maxage, and Expires to objects."""

    allowed_http_methods: Optional[str] = Field(default=UNSET, alias="allowedHTTPMethods")
    """The HTTP methods that are processed and forwarded to the distribution's origin. You can specify the following
    options: GET,HEAD - The distribution forwards the GET and HEAD methods. GET,HEAD,OPTIONS - The distribution forwards
    the GET, HEAD, and OPTIONS methods. GET,HEAD,OPTIONS,PUT,PATCH,POST,DELETE - The distribution forwards the GET,
    HEAD, OPTIONS, PUT, PATCH, POST, and DELETE methods. If you specify the third option, you might need to restrict
    access to your distribution's origin so users can't perform operations that you don't want them to. For example, you
    might not want users to have pe"""

    cached_http_methods: Optional[str] = Field(default=UNSET, alias="cachedHTTPMethods")
    """The HTTP method responses that are cached by your distribution. You can specify the following options: GET,HEAD -
    The distribution caches responses to the GET and HEAD methods. GET,HEAD,OPTIONS - The distribution caches responses
    to the GET, HEAD, and OPTIONS methods."""

    forwarded_cookies: Optional[CookieObject] = Field(default=UNSET, alias="forwardedCookies")
    forwarded_headers: Optional[HeaderObject] = Field(default=UNSET, alias="forwardedHeaders")
    forwarded_query_strings: Optional[QueryStringObject] = Field(default=UNSET, alias="forwardedQueryStrings")


class CacheSettingsDict(TypedDict):
    default_ttl: NotRequired[int]
    minimum_ttl: NotRequired[int]
    maximum_ttl: NotRequired[int]
    allowed_http_methods: NotRequired[str]
    cached_http_methods: NotRequired[str]
    forwarded_cookies: NotRequired[CookieObjectDict]
    forwarded_headers: NotRequired[HeaderObjectDict]
    forwarded_query_strings: NotRequired[QueryStringObjectDict]
