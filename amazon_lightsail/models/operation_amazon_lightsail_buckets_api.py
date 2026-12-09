from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operation_type import OperationTypeOrStr
from .enums.resource_type_operation import ResourceTypeOperationOrStr
from .enums.status_operation import StatusOperationOrStr
from .resource_location import ResourceLocation, ResourceLocationDict


class OperationAmazonLightsailBucketsApi(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the operation."""

    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The resource name."""

    resource_type: Optional[ResourceTypeOperationOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the operation was initialized (1479816991.349)."""

    location: Optional[ResourceLocation] = UNSET
    is_terminal: Optional[bool] = Field(default=UNSET, alias="isTerminal")
    """A Boolean value indicating whether the operation is terminal."""

    operation_details: Optional[str] = Field(default=UNSET, alias="operationDetails")
    """Details about the operation (Debian-1GB-Ohio-1)."""

    operation_type: Optional[OperationTypeOrStr] = Field(default=UNSET, alias="operationType")
    """The type of operation."""

    status: Optional[StatusOperationOrStr] = UNSET
    """The status of the operation."""

    status_changed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="statusChangedAt")
    """The timestamp when the status was changed (1479816991.349)."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code."""

    error_details: Optional[str] = Field(default=UNSET, alias="errorDetails")
    """The error details."""


class OperationAmazonLightsailBucketsApiDict(TypedDict):
    id: NotRequired[str]
    resource_name: NotRequired[str]
    resource_type: NotRequired[ResourceTypeOperationOrStr]
    created_at: NotRequired[RFC3339DateTime]
    location: NotRequired[ResourceLocationDict]
    is_terminal: NotRequired[bool]
    operation_details: NotRequired[str]
    operation_type: NotRequired[OperationTypeOrStr]
    status: NotRequired[StatusOperationOrStr]
    status_changed_at: NotRequired[RFC3339DateTime]
    error_code: NotRequired[str]
    error_details: NotRequired[str]
