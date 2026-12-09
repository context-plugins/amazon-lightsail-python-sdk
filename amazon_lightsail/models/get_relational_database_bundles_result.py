from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .relational_database_bundle import RelationalDatabaseBundle, RelationalDatabaseBundleDict


class GetRelationalDatabaseBundlesResult(SdkBaseModel):
    bundles: Optional[list[RelationalDatabaseBundle]] = UNSET
    """An object describing the result of your get relational database bundles request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetRelationalDatabaseBundles
    request and specify the next page token using the pageToken parameter."""


class GetRelationalDatabaseBundlesResultDict(TypedDict):
    bundles: NotRequired[list[RelationalDatabaseBundleDict]]
    next_page_token: NotRequired[str]
