from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceRecord(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the record."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The DNS record type."""

    value: Optional[str] = UNSET
    """The value for the DNS record."""


class ResourceRecordDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    value: NotRequired[str]
