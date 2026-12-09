from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRelationalDatabaseSnapshotRequest(SdkBaseModel):
    relational_database_snapshot_name: str = Field(alias="relationalDatabaseSnapshotName")
    """The name of the database snapshot for which to get information."""


class GetRelationalDatabaseSnapshotRequestDict(TypedDict):
    relational_database_snapshot_name: str
