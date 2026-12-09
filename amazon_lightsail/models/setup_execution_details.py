from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_lightsail_setup_api import StatusAmazonLightsailSetupApiOrStr


class SetupExecutionDetails(SdkBaseModel):
    command: Optional[str] = UNSET
    """The command that was executed."""

    date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateTime")
    """The timestamp for when the request was run."""

    name: Optional[str] = UNSET
    """The name of the target resource."""

    status: Optional[StatusAmazonLightsailSetupApiOrStr] = UNSET
    """The status of the SetupInstanceHttps request."""

    standard_error: Optional[str] = Field(default=UNSET, alias="standardError")
    """The text written by the command to stderr."""

    standard_output: Optional[str] = Field(default=UNSET, alias="standardOutput")
    """The text written by the command to stdout."""

    version: Optional[str] = UNSET
    """The current version of the script.."""


class SetupExecutionDetailsDict(TypedDict):
    command: NotRequired[str]
    date_time: NotRequired[RFC3339DateTime]
    name: NotRequired[str]
    status: NotRequired[StatusAmazonLightsailSetupApiOrStr]
    standard_error: NotRequired[str]
    standard_output: NotRequired[str]
    version: NotRequired[str]
