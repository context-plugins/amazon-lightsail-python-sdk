from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRelationalDatabaseLogStreamsResult(SdkBaseModel):
    log_streams: Optional[list[str]] = Field(default=UNSET, alias="logStreams")
    """An object describing the result of your get relational database log streams request."""


class GetRelationalDatabaseLogStreamsResultDict(TypedDict):
    log_streams: NotRequired[list[str]]
