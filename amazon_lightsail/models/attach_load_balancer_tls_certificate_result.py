from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class AttachLoadBalancerTlsCertificateResult(SdkBaseModel):
    operations: Optional[list[Operation]] = UNSET
    """An array of objects that describe the result of the action, such as the status of the request, the timestamp of
    the request, and the resources affected by the request. These SSL/TLS certificates are only usable by Lightsail load
    balancers. You can't get the certificate and use it for another purpose."""


class AttachLoadBalancerTlsCertificateResultDict(TypedDict):
    operations: NotRequired[list[OperationDict]]
