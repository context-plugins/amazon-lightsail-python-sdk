from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachCertificateFromDistributionRequest(SdkBaseModel):
    distribution_name: str = Field(alias="distributionName")
    """The name of the distribution from which to detach the certificate. Use the GetDistributions action to get a list
    of distribution names that you can specify."""


class DetachCertificateFromDistributionRequestDict(TypedDict):
    distribution_name: str
