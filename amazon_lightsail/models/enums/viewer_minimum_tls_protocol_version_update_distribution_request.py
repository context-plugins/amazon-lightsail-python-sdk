from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViewerMinimumTlsProtocolVersionUpdateDistributionRequest(str, Enum):
    """Use this parameter to update the minimum TLS protocol version for the SSL/TLS certificate that's attached to the
    distribution."""

    TL_SV1_1_2016 = "TLSv1.1_2016"
    TL_SV1_2_2018 = "TLSv1.2_2018"
    TL_SV1_2_2019 = "TLSv1.2_2019"
    TL_SV1_2_2021 = "TLSv1.2_2021"

    __str__ = str.__str__


ViewerMinimumTlsProtocolVersionUpdateDistributionRequestOrStr: TypeAlias = Annotated[
    ViewerMinimumTlsProtocolVersionUpdateDistributionRequest | str,
    open_enum_validator(ViewerMinimumTlsProtocolVersionUpdateDistributionRequest),
]
