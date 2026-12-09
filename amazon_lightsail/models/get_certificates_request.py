from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.certificate_status import CertificateStatusOrStr


class GetCertificatesRequest(SdkBaseModel):
    certificate_statuses: Optional[list[CertificateStatusOrStr]] = Field(default=UNSET, alias="certificateStatuses")
    """The status of the certificates for which to return information. For example, specify ISSUED to return only
    certificates with an ISSUED status. When omitted, the response includes all of your certificates in the Amazon Web
    Services Region where the request is made, regardless of their current status."""

    include_certificate_details: Optional[bool] = Field(default=UNSET, alias="includeCertificateDetails")
    """Indicates whether to include detailed information about the certificates in the response. When omitted, the
    response includes only the certificate names, Amazon Resource Names (ARNs), domain names, and tags."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name for the certificate for which to return information. When omitted, the response includes all of your
    certificates in the Amazon Web Services Region where the request is made."""

    page_token: Optional[str] = Field(default=UNSET, alias="pageToken")
    """The token to advance to the next page of results from your request. To get a page token, perform an initial
    GetCertificates request. If your results are paginated, the response will return a next page token that you can
    specify as the page token in a subsequent request."""


class GetCertificatesRequestDict(TypedDict):
    certificate_statuses: NotRequired[list[CertificateStatusOrStr]]
    include_certificate_details: NotRequired[bool]
    certificate_name: NotRequired[str]
    page_token: NotRequired[str]
