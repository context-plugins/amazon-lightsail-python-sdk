from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartRelationalDatabaseRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database to start."""


class StartRelationalDatabaseRequestDict(TypedDict):
    relational_database_name: str
