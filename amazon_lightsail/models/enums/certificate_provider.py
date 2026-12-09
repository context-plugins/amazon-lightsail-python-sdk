from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateProvider(str, Enum):
    """The Certificate Authority (CA) that issues the SSL/TLS certificate."""

    LETS_ENCRYPT = "LetsEncrypt"

    __str__ = str.__str__


CertificateProviderOrStr: TypeAlias = Annotated[CertificateProvider | str, open_enum_validator(CertificateProvider)]
