from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCertificateRequest(SdkBaseModel):
    certificate_name: str = Field(alias="certificateName")
    """The name of the certificate to delete. Use the GetCertificates action to get a list of certificate names that you
    can specify."""


class DeleteCertificateRequestDict(TypedDict):
    certificate_name: str
