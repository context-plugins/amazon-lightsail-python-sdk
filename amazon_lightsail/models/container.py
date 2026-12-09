from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ports import PortsOrStr


class Container(SdkBaseModel):
    image: Optional[str] = UNSET
    """The name of the image used for the container. Container images sourced from your Lightsail container service,
    that are registered and stored on your service, start with a colon (:). For example, if your container service name
    is container-service-1, the container image label is mystaticsite, and you want to use the third (3) version of the
    registered container image, then you should specify :container-service-1.mystaticsite.3. To use the latest version
    of a container image, specify latest instead of a version number (for example,
    :container-service-1.mystaticsite.latest). Lightsail will automa"""

    command: Optional[list[str]] = UNSET
    """The launch command for the container."""

    environment: Optional[dict[str, str]] = UNSET
    """The environment variables of the container."""

    ports: Optional[dict[str, PortsOrStr]] = UNSET
    """The open firewall ports of the container."""


class ContainerDict(TypedDict):
    image: NotRequired[str]
    command: NotRequired[list[str]]
    environment: NotRequired[dict[str, str]]
    ports: NotRequired[dict[str, PortsOrStr]]
