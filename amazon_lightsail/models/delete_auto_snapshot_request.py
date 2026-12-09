from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAutoSnapshotRequest(SdkBaseModel):
    resource_name: str = Field(alias="resourceName")
    """The name of the source instance or disk from which to delete the automatic snapshot."""

    date: str
    """The date of the automatic snapshot to delete in YYYY-MM-DD format. Use the get auto snapshots operation to get
    the available automatic snapshots for a resource."""


class DeleteAutoSnapshotRequestDict(TypedDict):
    resource_name: str
    date: str
