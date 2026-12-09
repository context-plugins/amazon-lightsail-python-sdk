from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetupInstanceHttpsRequest(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the Lightsail instance."""

    email_address: str = Field(alias="emailAddress")
    """The contact method for SSL/TLS certificate renewal alerts. You can enter one email address."""

    domain_names: list[str] = Field(alias="domainNames")
    """The name of the domain and subdomains that were specified for the SSL/TLS certificate."""

    certificate_provider: Literal["LetsEncrypt"] = Field(default="LetsEncrypt", alias="certificateProvider")
    """The certificate authority that issues the SSL/TLS certificate."""


class SetupInstanceHttpsRequestDict(TypedDict):
    instance_name: str
    email_address: str
    domain_names: list[str]
    certificate_provider: Literal["LetsEncrypt"]
