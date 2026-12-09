from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .name_servers_update_state import NameServersUpdateState, NameServersUpdateStateDict
from .r53_hosted_zone_deletion_state import R53HostedZoneDeletionState, R53HostedZoneDeletionStateDict


class RegisteredDomainDelegationInfo(SdkBaseModel):
    name_servers_update_state: Optional[NameServersUpdateState] = Field(default=UNSET, alias="nameServersUpdateState")
    r53_hosted_zone_deletion_state: Optional[R53HostedZoneDeletionState] = Field(
        default=UNSET, alias="r53HostedZoneDeletionState"
    )


class RegisteredDomainDelegationInfoDict(TypedDict):
    name_servers_update_state: NotRequired[NameServersUpdateStateDict]
    r53_hosted_zone_deletion_state: NotRequired[R53HostedZoneDeletionStateDict]
