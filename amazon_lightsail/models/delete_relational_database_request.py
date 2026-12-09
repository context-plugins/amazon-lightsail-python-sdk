from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRelationalDatabaseRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of the database that you are deleting."""

    skip_final_snapshot: Optional[bool] = Field(default=UNSET, alias="skipFinalSnapshot")
    """Determines whether a final database snapshot is created before your database is deleted. If true is specified, no
    database snapshot is created. If false is specified, a database snapshot is created before your database is deleted.
    You must specify the final relational database snapshot name parameter if the skip final snapshot parameter is
    false. Default: false"""

    final_relational_database_snapshot_name: Optional[str] = Field(
        default=UNSET, alias="finalRelationalDatabaseSnapshotName"
    )
    """The name of the database snapshot created if skip final snapshot is false, which is the default value for that
    parameter. Specifying this parameter and also specifying the skip final snapshot parameter to true results in an
    error. Constraints: Must contain from 2 to 255 alphanumeric characters, or hyphens. The first and last character
    must be a letter or number."""


class DeleteRelationalDatabaseRequestDict(TypedDict):
    relational_database_name: str
    skip_final_snapshot: NotRequired[bool]
    final_relational_database_snapshot_name: NotRequired[str]
