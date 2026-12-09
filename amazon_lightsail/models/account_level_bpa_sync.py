from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.message import MessageOrStr
from .enums.status_account_level_bpa_sync import StatusAccountLevelBpaSyncOrStr


class AccountLevelBpaSync(SdkBaseModel):
    status: Optional[StatusAccountLevelBpaSyncOrStr] = UNSET
    """The status of the account-level BPA synchronization. The following statuses are possible: InSync - Account-level
    BPA is synchronized. The Amazon S3 account-level BPA configuration applies to your Lightsail buckets. NeverSynced -
    Synchronization has not yet happened. The Amazon S3 account-level BPA configuration does not apply to your Lightsail
    buckets. Failed - Synchronization failed. The Amazon S3 account-level BPA configuration does not apply to your
    Lightsail buckets. Defaulted - Synchronization failed and account-level BPA for your Lightsail buckets is defaulted
    to active. You might need t"""

    last_synced_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSyncedAt")
    """The timestamp of when the account-level BPA configuration was last synchronized. This value is null when the
    account-level BPA configuration has not been synchronized."""

    message: Optional[MessageOrStr] = UNSET
    """A message that provides a reason for a Failed or Defaulted synchronization status. The following messages are
    possible: SYNC_ON_HOLD - The synchronization has not yet happened. This status message occurs immediately after you
    create your first Lightsail bucket. This status message should change after the first synchronization happens,
    approximately 1 hour after the first bucket is created. DEFAULTED_FOR_SLR_MISSING - The synchronization failed
    because the required service-linked role is missing from your Amazon Web Services account. The account-level BPA
    configuration for your Lightsail bucket"""

    bpa_impacts_lightsail: Optional[bool] = Field(default=UNSET, alias="bpaImpactsLightsail")
    """A Boolean value that indicates whether account-level block public access is affecting your Lightsail buckets."""


class AccountLevelBpaSyncDict(TypedDict):
    status: NotRequired[StatusAccountLevelBpaSyncOrStr]
    last_synced_at: NotRequired[RFC3339DateTime]
    message: NotRequired[MessageOrStr]
    bpa_impacts_lightsail: NotRequired[bool]
