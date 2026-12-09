from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRelationalDatabaseRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of the database that you are looking up."""


class GetRelationalDatabaseRequestDict(TypedDict):
    relational_database_name: str
