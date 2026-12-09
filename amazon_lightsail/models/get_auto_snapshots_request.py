from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAutoSnapshotsRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The name of the source instance or disk from which to get automatic snapshot information."""


class GetAutoSnapshotsRequestDict(TypedDict):
    resource_name: str
