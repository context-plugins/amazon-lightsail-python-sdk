from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.validation_status_load_balancer_tls_certificate_domain_validation_option import (
    ValidationStatusLoadBalancerTlsCertificateDomainValidationOptionOrStr,
)


class LoadBalancerTlsCertificateDomainValidationOption(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The fully qualified domain name in the certificate request."""

    validation_status: Optional[ValidationStatusLoadBalancerTlsCertificateDomainValidationOptionOrStr] = Field(
        default=UNSET, alias="validationStatus"
    )
    """The status of the domain validation. Valid values are listed below."""


class LoadBalancerTlsCertificateDomainValidationOptionDict(TypedDict):
    domain_name: NotRequired[str]
    validation_status: NotRequired[ValidationStatusLoadBalancerTlsCertificateDomainValidationOptionOrStr]
