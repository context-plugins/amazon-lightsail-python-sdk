from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDomainRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The domain name for which your want to return information about."""


class GetDomainRequestDict(TypedDict):
    domain_name: str
