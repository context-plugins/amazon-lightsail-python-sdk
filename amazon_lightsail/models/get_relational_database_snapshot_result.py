from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .relational_database_snapshot import RelationalDatabaseSnapshot, RelationalDatabaseSnapshotDict


class GetRelationalDatabaseSnapshotResult(SdkBaseModel):
    relational_database_snapshot: Optional[RelationalDatabaseSnapshot] = Field(
        default=UNSET, alias="relationalDatabaseSnapshot"
    )


class GetRelationalDatabaseSnapshotResultDict(TypedDict):
    relational_database_snapshot: NotRequired[RelationalDatabaseSnapshotDict]
