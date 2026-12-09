from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DistributionCustomErrorResponse(SdkBaseModel):
    error_code: Optional[int] = Field(default=UNSET, alias="errorCode")
    """The HTTP error code from the origin that triggers the custom error response (for example, 403 or 404)."""

    response_code: Optional[str] = Field(default=UNSET, alias="responseCode")
    """The HTTP status code that the distribution returns to the viewer for the custom error response."""

    response_page_path: Optional[str] = Field(default=UNSET, alias="responsePagePath")
    """The path to the custom error page that the distribution returns to the viewer (for example, /404.html). The path
    must begin with a forward slash (/) and reference an object that is available from the origin."""

    error_caching_min_ttl: Optional[int] = Field(default=UNSET, alias="errorCachingMinTTL")
    """The minimum time, in seconds, that the distribution caches the custom error response before requesting the object
    again from the origin. If you don't specify a value, the default is 10 seconds."""


class DistributionCustomErrorResponseDict(TypedDict):
    error_code: NotRequired[int]
    response_code: NotRequired[str]
    response_page_path: NotRequired[str]
    error_caching_min_ttl: NotRequired[int]
