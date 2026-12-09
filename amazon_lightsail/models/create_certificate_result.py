from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_summary import CertificateSummary, CertificateSummaryDict
from .operation import Operation, OperationDict


class CreateCertificateResult(SdkBaseModel):
    certificate: Optional[CertificateSummary] = UNSET
    operations: Optional[list[Operation]] = UNSET
    """An array of objects that describe the result of the action, such as the status of the request, the timestamp of
    the request, and the resources affected by the request."""


class CreateCertificateResultDict(TypedDict):
    certificate: NotRequired[CertificateSummaryDict]
    operations: NotRequired[list[OperationDict]]
