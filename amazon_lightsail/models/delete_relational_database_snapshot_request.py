from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRelationalDatabaseSnapshotRequest(SdkBaseModel):
    relational_database_snapshot_name: str = Field(alias="relationalDatabaseSnapshotName")
    """The name of the database snapshot that you are deleting."""


class DeleteRelationalDatabaseSnapshotRequestDict(TypedDict):
    relational_database_snapshot_name: str
