from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_snapshot_record import ExportSnapshotRecord, ExportSnapshotRecordDict


class GetExportSnapshotRecordsResult(SdkBaseModel):
    export_snapshot_records: Optional[list[ExportSnapshotRecord]] = Field(default=UNSET, alias="exportSnapshotRecords")
    """A list of objects describing the export snapshot records."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """The token to advance to the next page of results from your request. A next page token is not returned if there
    are no more results to display. To get the next page of results, perform another GetExportSnapshotRecords request
    and specify the next page token using the pageToken parameter."""


class GetExportSnapshotRecordsResultDict(TypedDict):
    export_snapshot_records: NotRequired[list[ExportSnapshotRecordDict]]
    next_page_token: NotRequired[str]
