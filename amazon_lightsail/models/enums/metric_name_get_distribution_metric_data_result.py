from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameGetDistributionMetricDataResult(str, Enum):
    """The name of the metric returned."""

    REQUESTS = "Requests"
    BYTES_DOWNLOADED = "BytesDownloaded"
    BYTES_UPLOADED = "BytesUploaded"
    TOTAL_ERROR_RATE = "TotalErrorRate"
    HTTP4XX_ERROR_RATE = "Http4xxErrorRate"
    HTTP5XX_ERROR_RATE = "Http5xxErrorRate"
    WAF_ALLOWED_REQUESTS = "WafAllowedRequests"
    WAF_BLOCKED_REQUESTS = "WafBlockedRequests"

    __str__ = str.__str__


MetricNameGetDistributionMetricDataResultOrStr: TypeAlias = Annotated[
    MetricNameGetDistributionMetricDataResult | str, open_enum_validator(MetricNameGetDistributionMetricDataResult)
]
