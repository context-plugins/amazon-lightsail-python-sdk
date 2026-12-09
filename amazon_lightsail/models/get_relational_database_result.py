from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .relational_database import RelationalDatabase, RelationalDatabaseDict


class GetRelationalDatabaseResult(SdkBaseModel):
    relational_database: Optional[RelationalDatabase] = Field(default=UNSET, alias="relationalDatabase")


class GetRelationalDatabaseResultDict(TypedDict):
    relational_database: NotRequired[RelationalDatabaseDict]
