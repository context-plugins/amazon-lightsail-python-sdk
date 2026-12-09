from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.certificate_provider import CertificateProviderOrStr


class SetupRequest(SdkBaseModel):
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    """The name of the Lightsail instance."""

    domain_names: Optional[list[str]] = Field(default=UNSET, alias="domainNames")
    """The name of the domain and subdomains that the SSL/TLS certificate secures."""

    certificate_provider: Optional[CertificateProviderOrStr] = Field(default=UNSET, alias="certificateProvider")
    """The Certificate Authority (CA) that issues the SSL/TLS certificate."""


class SetupRequestDict(TypedDict):
    instance_name: NotRequired[str]
    domain_names: NotRequired[list[str]]
    certificate_provider: NotRequired[CertificateProviderOrStr]
