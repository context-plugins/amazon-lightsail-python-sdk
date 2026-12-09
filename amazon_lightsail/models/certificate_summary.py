from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict
from .tag_model import TagModel, TagModelDict


class CertificateSummary(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The Amazon Resource Name (ARN) of the certificate."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name of the certificate."""

    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The domain name of the certificate."""

    certificate_detail: Optional[Certificate] = Field(default=UNSET, alias="certificateDetail")
    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""


class CertificateSummaryDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_name: NotRequired[str]
    domain_name: NotRequired[str]
    certificate_detail: NotRequired[CertificateDict]
    tags: NotRequired[list[TagModelDict]]
