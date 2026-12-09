from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.renewal_status_load_balancer_tls_certificate_renewal_summary import (
    RenewalStatusLoadBalancerTlsCertificateRenewalSummaryOrStr,
)
from .load_balancer_tls_certificate_domain_validation_option import (
    LoadBalancerTlsCertificateDomainValidationOption,
    LoadBalancerTlsCertificateDomainValidationOptionDict,
)


class LoadBalancerTlsCertificateRenewalSummary(SdkBaseModel):
    renewal_status: Optional[RenewalStatusLoadBalancerTlsCertificateRenewalSummaryOrStr] = Field(
        default=UNSET, alias="renewalStatus"
    )
    """The renewal status of the certificate. The following renewal status are possible: PendingAutoRenewal - Lightsail
    is attempting to automatically validate the domain names of the certificate. No further action is required.
    PendingValidation - Lightsail couldn't automatically validate one or more domain names of the certificate. You must
    take action to validate these domain names or the certificate won't be renewed. Check to make sure your
    certificate's domain validation records exist in your domain's DNS, and that your certificate remains in use.
    Success - All domain names in the certificate are"""

    domain_validation_options: Optional[list[LoadBalancerTlsCertificateDomainValidationOption]] = Field(
        default=UNSET, alias="domainValidationOptions"
    )
    """Contains information about the validation of each domain name in the certificate, as it pertains to Lightsail's
    managed renewal. This is different from the initial validation that occurs as a result of the RequestCertificate
    request."""


class LoadBalancerTlsCertificateRenewalSummaryDict(TypedDict):
    renewal_status: NotRequired[RenewalStatusLoadBalancerTlsCertificateRenewalSummaryOrStr]
    domain_validation_options: NotRequired[list[LoadBalancerTlsCertificateDomainValidationOptionDict]]
