from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.validation_status_load_balancer_tls_certificate_domain_validation_record import (
    ValidationStatusLoadBalancerTlsCertificateDomainValidationRecordOrStr,
)
from .load_balancer_tls_certificate_dns_record_creation_state import (
    LoadBalancerTlsCertificateDnsRecordCreationState,
    LoadBalancerTlsCertificateDnsRecordCreationStateDict,
)


class LoadBalancerTlsCertificateDomainValidationRecord(SdkBaseModel):
    name: Optional[str] = UNSET
    """A fully qualified domain name in the certificate. For example, example.com."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of validation record. For example, CNAME for domain validation."""

    value: Optional[str] = UNSET
    """The value for that type."""

    validation_status: Optional[ValidationStatusLoadBalancerTlsCertificateDomainValidationRecordOrStr] = Field(
        default=UNSET, alias="validationStatus"
    )
    """The validation status. Valid values are listed below."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The domain name against which your SSL/TLS certificate was validated."""

    dns_record_creation_state: Optional[LoadBalancerTlsCertificateDnsRecordCreationState] = Field(
        default=UNSET, alias="dnsRecordCreationState"
    )


class LoadBalancerTlsCertificateDomainValidationRecordDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    value: NotRequired[str]
    validation_status: NotRequired[ValidationStatusLoadBalancerTlsCertificateDomainValidationRecordOrStr]
    domain_name: NotRequired[str]
    dns_record_creation_state: NotRequired[LoadBalancerTlsCertificateDnsRecordCreationStateDict]
