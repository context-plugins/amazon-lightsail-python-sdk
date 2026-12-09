from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeLoadBalancerTlsCertificateDnsRecordCreationState(str, Enum):
    """The status code for the automated DNS record creation. Following are the possible values: SUCCEEDED - The
    validation records were successfully added. STARTED - The automatic DNS record creation has started. FAILED - The
    validation record addition failed."""

    SUCCEEDED = "SUCCEEDED"
    STARTED = "STARTED"
    FAILED = "FAILED"

    __str__ = str.__str__


CodeLoadBalancerTlsCertificateDnsRecordCreationStateOrStr: TypeAlias = Annotated[
    CodeLoadBalancerTlsCertificateDnsRecordCreationState | str,
    open_enum_validator(CodeLoadBalancerTlsCertificateDnsRecordCreationState),
]
