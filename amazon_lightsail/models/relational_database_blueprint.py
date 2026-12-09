from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine import EngineOrStr


class RelationalDatabaseBlueprint(SdkBaseModel):
    blueprint_id: Optional[str] = Field(default=UNSET, alias="blueprintId")
    """The ID for the database blueprint."""

    engine: Optional[EngineOrStr] = UNSET
    """The database software of the database blueprint (for example, MySQL)."""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The database engine version for the database blueprint (for example, 5.7.23)."""

    engine_description: Optional[str] = Field(default=UNSET, alias="engineDescription")
    """The description of the database engine for the database blueprint."""

    engine_version_description: Optional[str] = Field(default=UNSET, alias="engineVersionDescription")
    """The description of the database engine version for the database blueprint."""

    is_engine_default: Optional[bool] = Field(default=UNSET, alias="isEngineDefault")
    """A Boolean value indicating whether the engine version is the default for the database blueprint."""


class RelationalDatabaseBlueprintDict(TypedDict):
    blueprint_id: NotRequired[str]
    engine: NotRequired[EngineOrStr]
    engine_version: NotRequired[str]
    engine_description: NotRequired[str]
    engine_version_description: NotRequired[str]
    is_engine_default: NotRequired[bool]
