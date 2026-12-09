from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_entry import DomainEntry, DomainEntryDict


class DeleteDomainEntryRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The name of the domain entry to delete."""

    domain_entry: DomainEntry = Field(alias="domainEntry")


class DeleteDomainEntryRequestDict(TypedDict):
    domain_name: str
    domain_entry: DomainEntryDict
