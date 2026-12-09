from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_entry import DomainEntry, DomainEntryDict


class UpdateDomainEntryRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The name of the domain recordset to update."""

    domain_entry: DomainEntry = Field(alias="domainEntry")


class UpdateDomainEntryRequestDict(TypedDict):
    domain_name: str
    domain_entry: DomainEntryDict
