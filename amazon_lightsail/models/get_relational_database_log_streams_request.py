from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRelationalDatabaseLogStreamsRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database for which to get log streams."""


class GetRelationalDatabaseLogStreamsRequestDict(TypedDict):
    relational_database_name: str
