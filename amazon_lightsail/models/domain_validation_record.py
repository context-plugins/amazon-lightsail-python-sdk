from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dns_record_creation_state import DnsRecordCreationState, DnsRecordCreationStateDict
from .enums.validation_status import ValidationStatusOrStr
from .resource_record import ResourceRecord, ResourceRecordDict


class DomainValidationRecord(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The domain name of the certificate validation record. For example, example.com or www.example.com."""

    resource_record: Optional[ResourceRecord] = Field(default=UNSET, alias="resourceRecord")
    dns_record_creation_state: Optional[DnsRecordCreationState] = Field(default=UNSET, alias="dnsRecordCreationState")
    validation_status: Optional[ValidationStatusOrStr] = Field(default=UNSET, alias="validationStatus")
    """The validation status of the record."""


class DomainValidationRecordDict(TypedDict):
    domain_name: NotRequired[str]
    resource_record: NotRequired[ResourceRecordDict]
    dns_record_creation_state: NotRequired[DnsRecordCreationStateDict]
    validation_status: NotRequired[ValidationStatusOrStr]
