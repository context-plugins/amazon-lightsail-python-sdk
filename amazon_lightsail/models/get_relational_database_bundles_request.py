from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRelationalDatabaseBundlesRequest(SdkBaseModel):
    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetRelationalDatabaseBundles request. If your results are paginated, the response will return a next page token that
    you can specify as the page token in a subsequent request."""

    include_inactive: Optional[bool] = Field(default=UNSET, alias="includeInactive")
    """A Boolean value that indicates whether to include inactive (unavailable) bundles in the response of your
    request."""


class GetRelationalDatabaseBundlesRequestDict(TypedDict):
    page_token: NotRequired[str]
    include_inactive: NotRequired[bool]
