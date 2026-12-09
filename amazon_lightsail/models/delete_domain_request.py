from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDomainRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The specific domain name to delete."""


class DeleteDomainRequestDict(TypedDict):
    domain_name: str
