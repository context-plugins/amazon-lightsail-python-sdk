from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.comparison_operator import ComparisonOperatorOrStr
from .enums.contact_protocol import ContactProtocolOrStr
from .enums.metric_name import MetricNameOrStr
from .enums.notification_trigger import NotificationTriggerOrStr
from .enums.resource_type_amazon_lightsail_alarms_api import ResourceTypeAmazonLightsailAlarmsApiOrStr
from .enums.state_amazon_lightsail_alarms_api import StateAmazonLightsailAlarmsApiOrStr
from .enums.statistic import StatisticOrStr
from .enums.treat_missing_data import TreatMissingDataOrStr
from .enums.unit import UnitOrStr
from .monitored_resource_info import MonitoredResourceInfo, MonitoredResourceInfoDict
from .resource_location import ResourceLocation, ResourceLocationDict
from .tag_model import TagModel, TagModelDict


class Alarm(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the alarm."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the alarm."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the alarm was created."""

    location: Optional[ResourceLocation] = UNSET
    resource_type: Optional[ResourceTypeAmazonLightsailAlarmsApiOrStr] = Field(default=UNSET, alias="resourceType")
    """The Lightsail resource type of the alarm."""

    support_code: Optional[str] = Field(default=UNSET, alias="supportCode")
    """The support code. Include this code in your email to support when you have questions about your Lightsail alarm.
    This code enables our support team to look up your Lightsail information more easily."""

    monitored_resource_info: Optional[MonitoredResourceInfo] = Field(default=UNSET, alias="monitoredResourceInfo")
    comparison_operator: Optional[ComparisonOperatorOrStr] = Field(default=UNSET, alias="comparisonOperator")
    """The arithmetic operation used when comparing the specified statistic and threshold."""

    evaluation_periods: Optional[int] = Field(default=UNSET, alias="evaluationPeriods")
    """The number of periods over which data is compared to the specified threshold."""

    period: Optional[int] = UNSET
    """The period, in seconds, over which the statistic is applied."""

    threshold: Optional[float] = UNSET
    """The value against which the specified statistic is compared."""

    datapoints_to_alarm: Optional[int] = Field(default=UNSET, alias="datapointsToAlarm")
    """The number of data points that must not within the specified threshold to trigger the alarm."""

    treat_missing_data: Optional[TreatMissingDataOrStr] = Field(default=UNSET, alias="treatMissingData")
    """Specifies how the alarm handles missing data points. An alarm can treat missing data in the following ways:
    breaching - Assume the missing data is not within the threshold. Missing data counts towards the number of times the
    metric is not within the threshold. notBreaching - Assume the missing data is within the threshold. Missing data
    does not count towards the number of times the metric is not within the threshold. ignore - Ignore the missing data.
    Maintains the current alarm state. missing - Missing data is treated as missing."""

    statistic: Optional[StatisticOrStr] = UNSET
    """The statistic for the metric associated with the alarm. The following statistics are available: Minimum - The
    lowest value observed during the specified period. Use this value to determine low volumes of activity for your
    application. Maximum - The highest value observed during the specified period. Use this value to determine high
    volumes of activity for your application. Sum - All values submitted for the matching metric added together. You can
    use this statistic to determine the total volume of a metric. Average - The value of Sum / SampleCount during the
    specified period. By comparing this"""

    metric_name: Optional[MetricNameOrStr] = Field(default=UNSET, alias="metricName")
    """The name of the metric associated with the alarm."""

    state: Optional[StateAmazonLightsailAlarmsApiOrStr] = UNSET
    """The current state of the alarm. An alarm has the following possible states: ALARM - The metric is outside of the
    defined threshold. INSUFFICIENT_DATA - The alarm has just started, the metric is not available, or not enough data
    is available for the metric to determine the alarm state. OK - The metric is within the defined threshold."""

    unit: Optional[UnitOrStr] = UNSET
    """The unit of the metric associated with the alarm."""

    contact_protocols: Optional[list[ContactProtocolOrStr]] = Field(default=UNSET, alias="contactProtocols")
    """The contact protocols for the alarm, such as Email, SMS (text messaging), or both."""

    notification_triggers: Optional[list[NotificationTriggerOrStr]] = Field(default=UNSET, alias="notificationTriggers")
    """The alarm states that trigger a notification."""

    notification_enabled: Optional[bool] = Field(default=UNSET, alias="notificationEnabled")
    """Indicates whether the alarm is enabled."""

    tags: Optional[list[TagModel]] = UNSET
    """The tag keys and optional values for the resource. For more information about tags in Lightsail, see the Amazon
    Lightsail Developer Guide."""


class AlarmDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    resource_type: NotRequired[ResourceTypeAmazonLightsailAlarmsApiOrStr]
    support_code: NotRequired[str]
    monitored_resource_info: NotRequired[MonitoredResourceInfoDict]
    comparison_operator: NotRequired[ComparisonOperatorOrStr]
    evaluation_periods: NotRequired[int]
    period: NotRequired[int]
    threshold: NotRequired[float]
    datapoints_to_alarm: NotRequired[int]
    treat_missing_data: NotRequired[TreatMissingDataOrStr]
    statistic: NotRequired[StatisticOrStr]
    metric_name: NotRequired[MetricNameOrStr]
    state: NotRequired[StateAmazonLightsailAlarmsApiOrStr]
    unit: NotRequired[UnitOrStr]
    contact_protocols: NotRequired[list[ContactProtocolOrStr]]
    notification_triggers: NotRequired[list[NotificationTriggerOrStr]]
    notification_enabled: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
