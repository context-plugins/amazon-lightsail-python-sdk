from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .relational_database_parameter import RelationalDatabaseParameter, RelationalDatabaseParameterDict


class UpdateRelationalDatabaseParametersRequest(SdkBaseModel):
    relational_database_name: str = Field(alias="relationalDatabaseName")
    """The name of your database for which to update parameters."""

    parameters: list[RelationalDatabaseParameter]
    """The database parameters to update."""


class UpdateRelationalDatabaseParametersRequestDict(TypedDict):
    relational_database_name: str
    parameters: list[RelationalDatabaseParameterDict]
