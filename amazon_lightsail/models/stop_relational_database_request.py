from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopRelationalDatabaseRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database to stop."""

    relational_database_snapshot_name: Optional[str] = Field(default=UNSET, alias="relationalDatabaseSnapshotName")
    """The name of your new database snapshot to be created before stopping your database."""


class StopRelationalDatabaseRequestDict(TypedDict):
    relational_database_name: str
    relational_database_snapshot_name: NotRequired[str]
