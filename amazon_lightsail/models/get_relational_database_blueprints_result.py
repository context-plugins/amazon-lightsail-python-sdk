from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .relational_database_blueprint import RelationalDatabaseBlueprint, RelationalDatabaseBlueprintDict


class GetRelationalDatabaseBlueprintsResult(SdkBaseModel):
    blueprints: Optional[list[RelationalDatabaseBlueprint]] = UNSET
    """An object describing the result of your get relational database blueprints request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetRelationalDatabaseBlueprints
    request and specify the next page token using the pageToken parameter."""


class GetRelationalDatabaseBlueprintsResultDict(TypedDict):
    blueprints: NotRequired[list[RelationalDatabaseBlueprintDict]]
    next_page_token: NotRequired[str]
