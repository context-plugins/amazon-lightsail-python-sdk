from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceHealthReason(str, Enum):
    """More information about the instance health. If the instanceHealth is healthy, then an instanceHealthReason value
    is not provided. If instanceHealth is initial, the instanceHealthReason value can be one of the following:
    Lb.RegistrationInProgress - The target instance is in the process of being registered with the load balancer.
    Lb.InitialHealthChecking - The Lightsail load balancer is still sending the target instance the minimum number of
    health checks required to determine its health status. If instanceHealth is unhealthy, the instanceHealthReason
    value can be one of the following: Instance."""

    LB_REGISTRATION_IN_PROGRESS = "Lb.RegistrationInProgress"
    LB_INITIAL_HEALTH_CHECKING = "Lb.InitialHealthChecking"
    LB_INTERNAL_ERROR = "Lb.InternalError"
    INSTANCE_RESPONSE_CODE_MISMATCH = "Instance.ResponseCodeMismatch"
    INSTANCE_TIMEOUT = "Instance.Timeout"
    INSTANCE_FAILED_HEALTH_CHECKS = "Instance.FailedHealthChecks"
    INSTANCE_NOT_REGISTERED = "Instance.NotRegistered"
    INSTANCE_NOT_IN_USE = "Instance.NotInUse"
    INSTANCE_DEREGISTRATION_IN_PROGRESS = "Instance.DeregistrationInProgress"
    INSTANCE_INVALID_STATE = "Instance.InvalidState"
    INSTANCE_IP_UNUSABLE = "Instance.IpUnusable"

    __str__ = str.__str__


InstanceHealthReasonOrStr: TypeAlias = Annotated[InstanceHealthReason | str, open_enum_validator(InstanceHealthReason)]
