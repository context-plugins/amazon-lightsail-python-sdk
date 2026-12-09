from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_formation_stack_record import CloudFormationStackRecord, CloudFormationStackRecordDict


class GetCloudFormationStackRecordsResult(SdkBaseModel):
    cloud_formation_stack_records: Optional[list[CloudFormationStackRecord]] = Field(
        default=UNSET, alias="cloudFormationStackRecords"
    )
    """A list of objects describing the CloudFormation stack records."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetCloudFormationStackRecords
    request and specify the next page token using the pageToken parameter."""


class GetCloudFormationStackRecordsResultDict(TypedDict):
    cloud_formation_stack_records: NotRequired[list[CloudFormationStackRecordDict]]
    next_page_token: NotRequired[str]
