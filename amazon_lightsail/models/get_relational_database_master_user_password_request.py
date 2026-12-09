from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.password_version import PasswordVersionOrStr


class GetRelationalDatabaseMasterUserPasswordRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database for which to get the master user password."""

    password_version: Optional[PasswordVersionOrStr] = Field(default=UNSET, alias="passwordVersion")
    """The password version to return. Specifying CURRENT or PREVIOUS returns the current or previous passwords
    respectively. Specifying PENDING returns the newest version of the password that will rotate to CURRENT. After the
    PENDING password rotates to CURRENT, the PENDING password is no longer available. Default: CURRENT"""


class GetRelationalDatabaseMasterUserPasswordRequestDict(TypedDict):
    relational_database_name: str
    password_version: NotRequired[PasswordVersionOrStr]
