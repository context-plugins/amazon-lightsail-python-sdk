from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_pair import KeyPair, KeyPairDict


class GetKeyPairsResult(SdkBaseModel):
    key_pairs: Optional[list[KeyPair]] = Field(default=UNSET, alias="keyPairs")
    """An array of key-value pairs containing information about the key pairs."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetKeyPairs request and specify the
    next page token using the pageToken parameter."""


class GetKeyPairsResultDict(TypedDict):
    key_pairs: NotRequired[list[KeyPairDict]]
    next_page_token: NotRequired[str]
