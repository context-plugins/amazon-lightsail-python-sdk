from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateRelationalDatabaseSnapshotRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of the database on which to base your new snapshot."""

    relational_database_snapshot_name: str = Field(alias="relationalDatabaseSnapshotName")
    """The name for your new database snapshot. Constraints: Must contain from 2 to 255 alphanumeric characters, or
    hyphens. The first and last character must be a letter or number."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the resource during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateRelationalDatabaseSnapshotRequestDict(TypedDict):
    relational_database_name: str
    relational_database_snapshot_name: str
    tags: NotRequired[list[TagModelDict]]
