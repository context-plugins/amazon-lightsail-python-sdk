from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AccessKeyLastUsed(SdkBaseModel):
    last_used_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUsedDate")
    """The date and time when the access key was most recently used. This value is null if the access key has not been
    used."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region where this access key was most recently used. This value is N/A if the access key
    has not been used."""

    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the Amazon Web Services service with which this access key was most recently used. This value is N/A
    if the access key has not been used."""


class AccessKeyLastUsedDict(TypedDict):
    last_used_date: NotRequired[RFC3339DateTime]
    region: NotRequired[str]
    service_name: NotRequired[str]
