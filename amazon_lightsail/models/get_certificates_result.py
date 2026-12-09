from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_summary import CertificateSummary, CertificateSummaryDict


class GetCertificatesResult(SdkBaseModel):
    certificates: Optional[list[CertificateSummary]] = UNSET
    """An object that describes certificates."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """If NextPageToken is returned there are more results available. The value of NextPageToken is a unique pagination
    token for each page. Make the call again using the returned token to retrieve the next page. Keep all other
    arguments unchanged."""


class GetCertificatesResultDict(TypedDict):
    certificates: NotRequired[list[CertificateSummaryDict]]
    next_page_token: NotRequired[str]
