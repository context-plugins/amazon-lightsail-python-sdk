from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_lightsail_container_services_api import CodeAmazonLightsailContainerServicesApiOrStr


class ContainerServiceStateDetail(SdkBaseModel):
    code: Optional[CodeAmazonLightsailContainerServicesApiOrStr] = UNSET
    """The state code of the container service. The following state codes are possible: The following state codes are
    possible if your container service is in a DEPLOYING or UPDATING state: CREATING_SYSTEM_RESOURCES - The system
    resources for your container service are being created. CREATING_NETWORK_INFRASTRUCTURE - The network infrastructure
    for your container service are being created. PROVISIONING_CERTIFICATE - The SSL/TLS certificate for your container
    service is being created. PROVISIONING_SERVICE - Your container service is being provisioned. CREATING_DEPLOYMENT -
    Your deployment is being crea"""

    message: Optional[str] = UNSET
    """A message that provides more information for the state code. The state detail is populated only when a container
    service is in a PENDING, DEPLOYING, or UPDATING state."""


class ContainerServiceStateDetailDict(TypedDict):
    code: NotRequired[CodeAmazonLightsailContainerServicesApiOrStr]
    message: NotRequired[str]
