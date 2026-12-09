from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_load_balancer_tls_certificate_dns_record_creation_state import (
    CodeLoadBalancerTlsCertificateDnsRecordCreationStateOrStr,
)


class LoadBalancerTlsCertificateDnsRecordCreationState(SdkBaseModel):
    code: Optional[CodeLoadBalancerTlsCertificateDnsRecordCreationStateOrStr] = UNSET
    """The status code for the automated DNS record creation. Following are the possible values: SUCCEEDED - The
    validation records were successfully added. STARTED - The automatic DNS record creation has started. FAILED - The
    validation record addition failed."""

    message: Optional[str] = UNSET
    """The message that describes the reason for the status code."""


class LoadBalancerTlsCertificateDnsRecordCreationStateDict(TypedDict):
    code: NotRequired[CodeLoadBalancerTlsCertificateDnsRecordCreationStateOrStr]
    message: NotRequired[str]
