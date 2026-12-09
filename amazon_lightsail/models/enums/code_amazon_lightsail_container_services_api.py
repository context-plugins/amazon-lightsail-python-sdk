from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonLightsailContainerServicesApi(str, Enum):
    """The state code of the container service. The following state codes are possible: The following state codes are
    possible if your container service is in a DEPLOYING or UPDATING state: CREATING_SYSTEM_RESOURCES - The system
    resources for your container service are being created. CREATING_NETWORK_INFRASTRUCTURE - The network infrastructure
    for your container service are being created. PROVISIONING_CERTIFICATE - The SSL/TLS certificate for your container
    service is being created. PROVISIONING_SERVICE - Your container service is being provisioned. CREATING_DEPLOYMENT -
    Your deployment is being crea"""

    CREATING_SYSTEM_RESOURCES = "CREATING_SYSTEM_RESOURCES"
    CREATING_NETWORK_INFRASTRUCTURE = "CREATING_NETWORK_INFRASTRUCTURE"
    PROVISIONING_CERTIFICATE = "PROVISIONING_CERTIFICATE"
    PROVISIONING_SERVICE = "PROVISIONING_SERVICE"
    CREATING_DEPLOYMENT = "CREATING_DEPLOYMENT"
    EVALUATING_HEALTH_CHECK = "EVALUATING_HEALTH_CHECK"
    ACTIVATING_DEPLOYMENT = "ACTIVATING_DEPLOYMENT"
    CERTIFICATE_LIMIT_EXCEEDED = "CERTIFICATE_LIMIT_EXCEEDED"
    UNKNOWN_ERROR = "UNKNOWN_ERROR"

    __str__ = str.__str__


CodeAmazonLightsailContainerServicesApiOrStr: TypeAlias = Annotated[
    CodeAmazonLightsailContainerServicesApi | str, open_enum_validator(CodeAmazonLightsailContainerServicesApi)
]
