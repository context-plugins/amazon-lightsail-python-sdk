from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketState(SdkBaseModel):
    code: Optional[str] = UNSET
    """The state code of the bucket. The following codes are possible: OK - The bucket is in a running state. Unknown -
    Creation of the bucket might have timed-out. You might want to delete the bucket and create a new one."""

    message: Optional[str] = UNSET
    """A message that describes the state of the bucket."""


class BucketStateDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
