from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .domain_validation_record import DomainValidationRecord, DomainValidationRecordDict
from .enums.renewal_status import RenewalStatusOrStr


class RenewalSummary(SdkBaseModel):
    domain_validation_records: Optional[list[DomainValidationRecord]] = Field(
        default=UNSET, alias="domainValidationRecords"
    )
    """An array of objects that describe the domain validation records of the certificate."""

    renewal_status: Optional[RenewalStatusOrStr] = Field(default=UNSET, alias="renewalStatus")
    """The renewal status of the certificate. The following renewal status are possible: PendingAutoRenewal - Lightsail
    is attempting to automatically validate the domain names of the certificate. No further action is required.
    PendingValidation - Lightsail couldn't automatically validate one or more domain names of the certificate. You must
    take action to validate these domain names or the certificate won't be renewed. Check to make sure your
    certificate's domain validation records exist in your domain's DNS, and that your certificate remains in use.
    Success - All domain names in the certificate are"""

    renewal_status_reason: Optional[str] = Field(default=UNSET, alias="renewalStatusReason")
    """The reason for the renewal status of the certificate."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the certificate was last updated."""


class RenewalSummaryDict(TypedDict):
    domain_validation_records: NotRequired[list[DomainValidationRecordDict]]
    renewal_status: NotRequired[RenewalStatusOrStr]
    renewal_status_reason: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
