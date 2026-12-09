from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonLightsailCostEstimateApi(str, Enum):
    LIGHTSAIL_20161128_GET_COST_ESTIMATE = "Lightsail_20161128.GetCostEstimate"

    __str__ = str.__str__


XAmzTargetAmazonLightsailCostEstimateApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonLightsailCostEstimateApi | str, open_enum_validator(XAmzTargetAmazonLightsailCostEstimateApi)
]
