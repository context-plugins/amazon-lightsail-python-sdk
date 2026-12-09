from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blueprint import Blueprint, BlueprintDict


class GetBlueprintsResult(SdkBaseModel):
    blueprints: Optional[list[Blueprint]] = UNSET
    """An array of key-value pairs that contains information about the available blueprints."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetBlueprints request and specify
    the next page token using the pageToken parameter."""


class GetBlueprintsResultDict(TypedDict):
    blueprints: NotRequired[list[BlueprintDict]]
    next_page_token: NotRequired[str]
