from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPeerVpc(str, Enum):
    LIGHTSAIL_20161128_PEER_VPC = "Lightsail_20161128.PeerVpc"

    __str__ = str.__str__


XAmzTargetPeerVpcOrStr: TypeAlias = Annotated[XAmzTargetPeerVpc | str, open_enum_validator(XAmzTargetPeerVpc)]
