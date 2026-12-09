from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationalDatabaseEndpoint(SdkBaseModel):
    port: Optional[int] = UNSET
    """Specifies the port that the database is listening on."""

    address: Optional[str] = UNSET
    """Specifies the DNS address of the database."""


class RelationalDatabaseEndpointDict(TypedDict):
    port: NotRequired[int]
    address: NotRequired[str]
