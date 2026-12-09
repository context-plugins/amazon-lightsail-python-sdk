from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lightsail_distribution import LightsailDistribution, LightsailDistributionDict
from .operation import Operation, OperationDict


class CreateDistributionResult(SdkBaseModel):
    distribution: Optional[LightsailDistribution] = UNSET
    operation: Optional[Operation] = UNSET


class CreateDistributionResultDict(TypedDict):
    distribution: NotRequired[LightsailDistributionDict]
    operation: NotRequired[OperationDict]
