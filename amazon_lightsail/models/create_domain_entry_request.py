from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_entry import DomainEntry, DomainEntryDict


class CreateDomainEntryRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The domain name (example.com) for which you want to create the domain entry."""

    domain_entry: DomainEntry = Field(alias="domainEntry")


class CreateDomainEntryRequestDict(TypedDict):
    domain_name: str
    domain_entry: DomainEntryDict
