from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PendingModifiedRelationalDatabaseValues(SdkBaseModel):
    master_user_password: Optional[str] = Field(default=UNSET, alias="masterUserPassword")
    """The password for the master user of the database."""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The database engine version."""

    backup_retention_enabled: Optional[bool] = Field(default=UNSET, alias="backupRetentionEnabled")
    """A Boolean value indicating whether automated backup retention is enabled."""


class PendingModifiedRelationalDatabaseValuesDict(TypedDict):
    master_user_password: NotRequired[str]
    engine_version: NotRequired[str]
    backup_retention_enabled: NotRequired[bool]
