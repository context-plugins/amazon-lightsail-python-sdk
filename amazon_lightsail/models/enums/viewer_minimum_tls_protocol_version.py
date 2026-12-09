from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViewerMinimumTlsProtocolVersion(str, Enum):
    """The minimum TLS protocol version for the SSL/TLS certificate."""

    TL_SV1_1_2016 = "TLSv1.1_2016"
    TL_SV1_2_2018 = "TLSv1.2_2018"
    TL_SV1_2_2019 = "TLSv1.2_2019"
    TL_SV1_2_2021 = "TLSv1.2_2021"

    __str__ = str.__str__


ViewerMinimumTlsProtocolVersionOrStr: TypeAlias = Annotated[
    ViewerMinimumTlsProtocolVersion | str, open_enum_validator(ViewerMinimumTlsProtocolVersion)
]
