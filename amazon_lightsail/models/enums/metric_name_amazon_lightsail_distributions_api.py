from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricNameAmazonLightsailDistributionsApi(str, Enum):
    """The metric for which you want to return information. Valid distribution metric names are listed below, along with
    the most useful statistics to include in your request, and the published unit value. Requests - The total number of
    viewer requests received by your Lightsail distribution, for all HTTP methods, and for both HTTP and HTTPS requests.
    Statistics: The most useful statistic is Sum. Unit: The published unit is None. BytesDownloaded - The number of
    bytes downloaded by viewers for GET, HEAD, and OPTIONS requests. Statistics: The most useful statistic is Sum. Unit:
    The published unit is No"""

    REQUESTS = "Requests"
    BYTES_DOWNLOADED = "BytesDownloaded"
    BYTES_UPLOADED = "BytesUploaded"
    TOTAL_ERROR_RATE = "TotalErrorRate"
    HTTP4XX_ERROR_RATE = "Http4xxErrorRate"
    HTTP5XX_ERROR_RATE = "Http5xxErrorRate"
    WAF_ALLOWED_REQUESTS = "WafAllowedRequests"
    WAF_BLOCKED_REQUESTS = "WafBlockedRequests"

    __str__ = str.__str__


MetricNameAmazonLightsailDistributionsApiOrStr: TypeAlias = Annotated[
    MetricNameAmazonLightsailDistributionsApi | str, open_enum_validator(MetricNameAmazonLightsailDistributionsApi)
]
