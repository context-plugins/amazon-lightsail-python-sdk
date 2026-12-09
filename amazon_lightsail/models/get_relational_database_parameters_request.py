from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRelationalDatabaseParametersRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database for which to get parameters."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetRelationalDatabaseParameters request. If your results are paginated, the response will return a next page token
    that you can specify as the page token in a subsequent request."""


class GetRelationalDatabaseParametersRequestDict(TypedDict):
    relational_database_name: str
    page_token: NotRequired[str]
