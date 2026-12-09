from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetRelationalDatabaseMasterUserPasswordResult(SdkBaseModel):
    master_user_password: Optional[str] = Field(default=UNSET, alias="masterUserPassword")
    """The master user password for the password version specified."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the specified version of the master user password was created."""


class GetRelationalDatabaseMasterUserPasswordResultDict(TypedDict):
    master_user_password: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
