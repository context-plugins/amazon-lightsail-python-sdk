from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateCertificateRequest(SdkBaseModel):
    certificate_name: str = Field(alias="certificateName")
    """The name for the certificate."""

    domain_name: str = Field(alias="domainName")
    """The domain name (example.com) for the certificate."""

    subject_alternative_names: Optional[list[str]] = Field(default=UNSET, alias="subjectAlternativeNames")
    """An array of strings that specify the alternate domains (example2.com) and subdomains (blog.example.com) for the
    certificate. You can specify a maximum of nine alternate domains (in addition to the primary domain name). Wildcard
    domain entries (*.example.com) are not supported."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values to add to the certificate during create. Use the TagResource action to tag a
    resource after it's created."""


class CreateCertificateRequestDict(TypedDict):
    certificate_name: str
    domain_name: str
    subject_alternative_names: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
