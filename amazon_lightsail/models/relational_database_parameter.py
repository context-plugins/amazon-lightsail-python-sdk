from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationalDatabaseParameter(SdkBaseModel):
    allowed_values: Optional[str] = Field(default=UNSET, alias="allowedValues")
    """Specifies the valid range of values for the parameter."""

    apply_method: Optional[str] = Field(default=UNSET, alias="applyMethod")
    """Indicates when parameter updates are applied. Can be immediate or pending-reboot."""

    apply_type: Optional[str] = Field(default=UNSET, alias="applyType")
    """Specifies the engine-specific parameter type."""

    data_type: Optional[str] = Field(default=UNSET, alias="dataType")
    """Specifies the valid data type for the parameter."""

    description: Optional[str] = UNSET
    """Provides a description of the parameter."""

    is_modifiable: Optional[bool] = Field(default=UNSET, alias="isModifiable")
    """A Boolean value indicating whether the parameter can be modified."""

    parameter_name: Optional[str] = Field(default=UNSET, alias="parameterName")
    """Specifies the name of the parameter."""

    parameter_value: Optional[str] = Field(default=UNSET, alias="parameterValue")
    """Specifies the value of the parameter."""


class RelationalDatabaseParameterDict(TypedDict):
    allowed_values: NotRequired[str]
    apply_method: NotRequired[str]
    apply_type: NotRequired[str]
    data_type: NotRequired[str]
    description: NotRequired[str]
    is_modifiable: NotRequired[bool]
    parameter_name: NotRequired[str]
    parameter_value: NotRequired[str]
