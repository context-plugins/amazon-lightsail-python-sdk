from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_relational_database_error import (
    CreateRelationalDatabaseErrorBody,
    create_relational_database_error_mapper,
)
from ..errors.create_relational_database_from_snapshot_error import (
    CreateRelationalDatabaseFromSnapshotErrorBody,
    create_relational_database_from_snapshot_error_mapper,
)
from ..errors.create_relational_database_snapshot_error import (
    CreateRelationalDatabaseSnapshotErrorBody,
    create_relational_database_snapshot_error_mapper,
)
from ..errors.delete_relational_database_error import (
    DeleteRelationalDatabaseErrorBody,
    delete_relational_database_error_mapper,
)
from ..errors.delete_relational_database_snapshot_error import (
    DeleteRelationalDatabaseSnapshotErrorBody,
    delete_relational_database_snapshot_error_mapper,
)
from ..errors.get_relational_database_blueprints_error import (
    GetRelationalDatabaseBlueprintsErrorBody,
    get_relational_database_blueprints_error_mapper,
)
from ..errors.get_relational_database_bundles_error import (
    GetRelationalDatabaseBundlesErrorBody,
    get_relational_database_bundles_error_mapper,
)
from ..errors.get_relational_database_error import GetRelationalDatabaseErrorBody, get_relational_database_error_mapper
from ..errors.get_relational_database_events_error import (
    GetRelationalDatabaseEventsErrorBody,
    get_relational_database_events_error_mapper,
)
from ..errors.get_relational_database_log_events_error import (
    GetRelationalDatabaseLogEventsErrorBody,
    get_relational_database_log_events_error_mapper,
)
from ..errors.get_relational_database_log_streams_error import (
    GetRelationalDatabaseLogStreamsErrorBody,
    get_relational_database_log_streams_error_mapper,
)
from ..errors.get_relational_database_master_user_password_error import (
    GetRelationalDatabaseMasterUserPasswordErrorBody,
    get_relational_database_master_user_password_error_mapper,
)
from ..errors.get_relational_database_metric_data_error import (
    GetRelationalDatabaseMetricDataErrorBody,
    get_relational_database_metric_data_error_mapper,
)
from ..errors.get_relational_database_parameters_error import (
    GetRelationalDatabaseParametersErrorBody,
    get_relational_database_parameters_error_mapper,
)
from ..errors.get_relational_database_snapshot_error import (
    GetRelationalDatabaseSnapshotErrorBody,
    get_relational_database_snapshot_error_mapper,
)
from ..errors.get_relational_database_snapshots_error import (
    GetRelationalDatabaseSnapshotsErrorBody,
    get_relational_database_snapshots_error_mapper,
)
from ..errors.get_relational_databases_error import (
    GetRelationalDatabasesErrorBody,
    get_relational_databases_error_mapper,
)
from ..errors.reboot_relational_database2_error import (
    RebootRelationalDatabase2ErrorBody,
    reboot_relational_database2_error_mapper,
)
from ..errors.start_relational_database_error import (
    StartRelationalDatabaseErrorBody,
    start_relational_database_error_mapper,
)
from ..errors.stop_relational_database_error import (
    StopRelationalDatabaseErrorBody,
    stop_relational_database_error_mapper,
)
from ..errors.update_relational_database_error import (
    UpdateRelationalDatabaseErrorBody,
    update_relational_database_error_mapper,
)
from ..errors.update_relational_database_parameters_error import (
    UpdateRelationalDatabaseParametersErrorBody,
    update_relational_database_parameters_error_mapper,
)
from ..models.enums.x_amz_target_amazon_lightsail_relational_databases_api import (
    XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr,
)
from ..models.enums.x_amz_target_create_relational_database_from_snapshot import (
    XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr,
)
from ..models.enums.x_amz_target_create_relational_database_snapshot import (
    XAmzTargetCreateRelationalDatabaseSnapshotOrStr,
)
from ..models.enums.x_amz_target_delete_relational_database import XAmzTargetDeleteRelationalDatabaseOrStr
from ..models.enums.x_amz_target_delete_relational_database_snapshot import (
    XAmzTargetDeleteRelationalDatabaseSnapshotOrStr,
)
from ..models.enums.x_amz_target_get_relational_database import XAmzTargetGetRelationalDatabaseOrStr
from ..models.enums.x_amz_target_get_relational_database_blueprints import (
    XAmzTargetGetRelationalDatabaseBlueprintsOrStr,
)
from ..models.enums.x_amz_target_get_relational_database_bundles import XAmzTargetGetRelationalDatabaseBundlesOrStr
from ..models.enums.x_amz_target_get_relational_database_events import XAmzTargetGetRelationalDatabaseEventsOrStr
from ..models.enums.x_amz_target_get_relational_database_log_events import XAmzTargetGetRelationalDatabaseLogEventsOrStr
from ..models.enums.x_amz_target_get_relational_database_log_streams import (
    XAmzTargetGetRelationalDatabaseLogStreamsOrStr,
)
from ..models.enums.x_amz_target_get_relational_database_master_user_password import (
    XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr,
)
from ..models.enums.x_amz_target_get_relational_database_metric_data import (
    XAmzTargetGetRelationalDatabaseMetricDataOrStr,
)
from ..models.enums.x_amz_target_get_relational_database_parameters import (
    XAmzTargetGetRelationalDatabaseParametersOrStr,
)
from ..models.enums.x_amz_target_get_relational_database_snapshot import XAmzTargetGetRelationalDatabaseSnapshotOrStr
from ..models.enums.x_amz_target_get_relational_database_snapshots import XAmzTargetGetRelationalDatabaseSnapshotsOrStr
from ..models.enums.x_amz_target_get_relational_databases import XAmzTargetGetRelationalDatabasesOrStr
from ..models.enums.x_amz_target_reboot_relational_database import XAmzTargetRebootRelationalDatabaseOrStr
from ..models.enums.x_amz_target_start_relational_database import XAmzTargetStartRelationalDatabaseOrStr
from ..models.enums.x_amz_target_stop_relational_database import XAmzTargetStopRelationalDatabaseOrStr
from ..models.enums.x_amz_target_update_relational_database import XAmzTargetUpdateRelationalDatabaseOrStr
from ..models.enums.x_amz_target_update_relational_database_parameters import (
    XAmzTargetUpdateRelationalDatabaseParametersOrStr,
)
from ..server.server import Server


class RelationalDatabases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RelationalDatabasesWithRawResponse(client, server, auth)

    def create_relational_database(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new database in Amazon Lightsail. The create relational database operation supports tag-based
        access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_relational_database(x_amz_target, request_options=request_options))

    def create_relational_database_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new database from an existing database snapshot in Amazon Lightsail. You can create a new database
        from a snapshot in if something goes wrong with your original database, or to change it to a different plan,
        such as a high availability or standard plan. The create relational database from snapshot operation supports
        tag-based access control via request tags and resource tags applied to the resource identified by
        relationalDatabaseSnapshotName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_relational_database_from_snapshot(
                x_amz_target, request_options=request_options
            ),
        )

    def create_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of your database in Amazon Lightsail. You can use snapshots for backups, to make copies of
        a database, and to save data before deleting a database. The create relational database snapshot operation
        supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_relational_database_snapshot(x_amz_target, request_options=request_options)
        )

    def delete_relational_database(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a database in Amazon Lightsail. The delete relational database operation supports tag-based access
        control via resource tags applied to the resource identified by relationalDatabaseName. For more information,
        see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_relational_database(x_amz_target, request_options=request_options))

    def delete_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a database snapshot in Amazon Lightsail. The delete relational database snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For
        more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_relational_database_snapshot(x_amz_target, request_options=request_options)
        )

    def get_relational_database(
        self, x_amz_target: XAmzTargetGetRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_relational_database(x_amz_target, request_options=request_options))

    def get_relational_database_blueprints(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBlueprintsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of available database blueprints in Amazon Lightsail. A blueprint describes the major engine
        version of a database. You can use a blueprint ID to create a new database that runs a specific database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_blueprints(x_amz_target, request_options=request_options)
        )

    def get_relational_database_bundles(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBundlesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of bundles that are available in Amazon Lightsail. A bundle describes the performance
        specifications for a database. You can use a bundle ID to create a new database with explicit performance
        specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_bundles(x_amz_target, request_options=request_options)
        )

    def get_relational_database_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of events for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_events(x_amz_target, request_options=request_options)
        )

    def get_relational_database_log_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of log events for a database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_log_events(x_amz_target, request_options=request_options)
        )

    def get_relational_database_log_streams(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogStreamsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of available log streams for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_log_streams(x_amz_target, request_options=request_options)
        )

    def get_relational_database_master_user_password(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current, previous, or pending versions of the master user password for a Lightsail database. The
        GetRelationalDatabaseMasterUserPassword operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_master_user_password(
                x_amz_target, request_options=request_options
            ),
        )

    def get_relational_database_metric_data(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points of the specified metric for a database in Amazon Lightsail. Metrics report the
        utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly
        to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_metric_data(x_amz_target, request_options=request_options)
        )

    def get_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseParametersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all of the runtime parameters offered by the underlying database software, or engine, for a specific
        database in Amazon Lightsail. In addition to the parameter names and values, this operation returns other
        information about each parameter. This information includes whether changes require a reboot, whether the
        parameter is modifiable, the allowed values, and the data types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_parameters(x_amz_target, request_options=request_options)
        )

    def get_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific database snapshot in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_snapshot(x_amz_target, request_options=request_options)
        )

    def get_relational_database_snapshots(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all of your database snapshots in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_relational_database_snapshots(x_amz_target, request_options=request_options)
        )

    def get_relational_databases(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabasesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all of your databases in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_relational_databases(x_amz_target, request_options=request_options))

    def reboot_relational_database2(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.reboot_relational_database2(x_amz_target, request_options=request_options)
        )

    def start_relational_database(
        self,
        x_amz_target: XAmzTargetStartRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a specific database from a stopped state in Amazon Lightsail. To restart a database, use the reboot
        relational database operation. The start relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_relational_database(x_amz_target, request_options=request_options))

    def stop_relational_database(
        self,
        x_amz_target: XAmzTargetStopRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops a specific database that is currently running in Amazon Lightsail. If you don't manually start your
        database instance after it has been stopped for seven consecutive days, Amazon Lightsail automatically starts it
        for you. This action helps ensure that your database instance doesn't fall behind on any required maintenance
        updates. The stop relational database operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_relational_database(x_amz_target, request_options=request_options))

    def update_relational_database(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Allows the update of one or more attributes of a database in Amazon Lightsail. Updates are applied
        immediately, or in cases where the updates could result in an outage, are applied during the database's
        predefined maintenance window. The update relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_relational_database(x_amz_target, request_options=request_options))

    def update_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseParametersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Allows the update of one or more parameters of a database in Amazon Lightsail. Parameter updates don't cause
        outages; therefore, their application is not subject to the preferred maintenance window. However, there are two
        ways in which parameter updates are applied: dynamic or pending-reboot. Parameters marked with a dynamic apply
        type are applied immediately. Parameters marked with a pending-reboot apply type are applied only after the
        database is rebooted using the reboot relational database operation. The update relational database parameters
        operation supports tag-based access control via resource tags applied to the resource identified by
        relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_relational_database_parameters(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RelationalDatabasesWithRawResponse:
        return self._with_raw_response


class AsyncRelationalDatabases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRelationalDatabasesWithRawResponse(client, server, auth)

    async def create_relational_database(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new database in Amazon Lightsail. The create relational database operation supports tag-based
        access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_relational_database(x_amz_target, request_options=request_options)
        )

    async def create_relational_database_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new database from an existing database snapshot in Amazon Lightsail. You can create a new database
        from a snapshot in if something goes wrong with your original database, or to change it to a different plan,
        such as a high availability or standard plan. The create relational database from snapshot operation supports
        tag-based access control via request tags and resource tags applied to the resource identified by
        relationalDatabaseSnapshotName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_relational_database_from_snapshot(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of your database in Amazon Lightsail. You can use snapshots for backups, to make copies of
        a database, and to save data before deleting a database. The create relational database snapshot operation
        supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_relational_database_snapshot(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_relational_database(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a database in Amazon Lightsail. The delete relational database operation supports tag-based access
        control via resource tags applied to the resource identified by relationalDatabaseName. For more information,
        see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_relational_database(x_amz_target, request_options=request_options)
        )

    async def delete_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a database snapshot in Amazon Lightsail. The delete relational database snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For
        more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_relational_database_snapshot(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database(x_amz_target, request_options=request_options)
        )

    async def get_relational_database_blueprints(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBlueprintsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of available database blueprints in Amazon Lightsail. A blueprint describes the major engine
        version of a database. You can use a blueprint ID to create a new database that runs a specific database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_blueprints(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database_bundles(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBundlesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of bundles that are available in Amazon Lightsail. A bundle describes the performance
        specifications for a database. You can use a bundle ID to create a new database with explicit performance
        specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_bundles(x_amz_target, request_options=request_options)
        )

    async def get_relational_database_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of events for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_events(x_amz_target, request_options=request_options)
        )

    async def get_relational_database_log_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of log events for a database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_log_events(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database_log_streams(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of available log streams for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_log_streams(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database_master_user_password(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current, previous, or pending versions of the master user password for a Lightsail database. The
        GetRelationalDatabaseMasterUserPassword operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_master_user_password(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database_metric_data(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the data points of the specified metric for a database in Amazon Lightsail. Metrics report the
        utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly
        to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_metric_data(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all of the runtime parameters offered by the underlying database software, or engine, for a specific
        database in Amazon Lightsail. In addition to the parameter names and values, this operation returns other
        information about each parameter. This information includes whether changes require a reboot, whether the
        parameter is modifiable, the allowed values, and the data types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_parameters(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific database snapshot in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_snapshot(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_database_snapshots(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all of your database snapshots in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_database_snapshots(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_relational_databases(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabasesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all of your databases in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_relational_databases(x_amz_target, request_options=request_options)
        )

    async def reboot_relational_database2(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reboot_relational_database2(x_amz_target, request_options=request_options)
        )

    async def start_relational_database(
        self,
        x_amz_target: XAmzTargetStartRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a specific database from a stopped state in Amazon Lightsail. To restart a database, use the reboot
        relational database operation. The start relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_relational_database(x_amz_target, request_options=request_options)
        )

    async def stop_relational_database(
        self,
        x_amz_target: XAmzTargetStopRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops a specific database that is currently running in Amazon Lightsail. If you don't manually start your
        database instance after it has been stopped for seven consecutive days, Amazon Lightsail automatically starts it
        for you. This action helps ensure that your database instance doesn't fall behind on any required maintenance
        updates. The stop relational database operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_relational_database(x_amz_target, request_options=request_options)
        )

    async def update_relational_database(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allows the update of one or more attributes of a database in Amazon Lightsail. Updates are applied
        immediately, or in cases where the updates could result in an outage, are applied during the database's
        predefined maintenance window. The update relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_relational_database(x_amz_target, request_options=request_options)
        )

    async def update_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allows the update of one or more parameters of a database in Amazon Lightsail. Parameter updates don't cause
        outages; therefore, their application is not subject to the preferred maintenance window. However, there are two
        ways in which parameter updates are applied: dynamic or pending-reboot. Parameters marked with a dynamic apply
        type are applied immediately. Parameters marked with a pending-reboot apply type are applied only after the
        database is rebooted using the reboot relational database operation. The update relational database parameters
        operation supports tag-based access control via resource tags applied to the resource identified by
        relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AccountSetupInProgressException; RegionSetupInProgressException
                InvalidInputException; OperationFailureException NotFoundException ServiceException
                UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_relational_database_parameters(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRelationalDatabasesWithRawResponse:
        return self._with_raw_response


class RelationalDatabasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_relational_database(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRelationalDatabaseErrorBody]:
        """Creates a new database in Amazon Lightsail. The create relational database operation supports tag-based
        access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRelationalDatabase"),
            headers=[
                param[XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_relational_database_error_mapper,
            request_options=request_options,
        )

    def create_relational_database_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRelationalDatabaseFromSnapshotErrorBody]:
        """Creates a new database from an existing database snapshot in Amazon Lightsail. You can create a new database
        from a snapshot in if something goes wrong with your original database, or to change it to a different plan,
        such as a high availability or standard plan. The create relational database from snapshot operation supports
        tag-based access control via request tags and resource tags applied to the resource identified by
        relationalDatabaseSnapshotName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRelationalDatabaseFromSnapshot"),
            headers=[
                param[XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_relational_database_from_snapshot_error_mapper,
            request_options=request_options,
        )

    def create_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRelationalDatabaseSnapshotErrorBody]:
        """Creates a snapshot of your database in Amazon Lightsail. You can use snapshots for backups, to make copies of
        a database, and to save data before deleting a database. The create relational database snapshot operation
        supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRelationalDatabaseSnapshot"),
            headers=[
                param[XAmzTargetCreateRelationalDatabaseSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_relational_database_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_relational_database(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRelationalDatabaseErrorBody]:
        """Deletes a database in Amazon Lightsail. The delete relational database operation supports tag-based access
        control via resource tags applied to the resource identified by relationalDatabaseName. For more information,
        see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRelationalDatabase"),
            headers=[
                param[XAmzTargetDeleteRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_relational_database_error_mapper,
            request_options=request_options,
        )

    def delete_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRelationalDatabaseSnapshotErrorBody]:
        """Deletes a database snapshot in Amazon Lightsail. The delete relational database snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For
        more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRelationalDatabaseSnapshot"),
            headers=[
                param[XAmzTargetDeleteRelationalDatabaseSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_relational_database_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_relational_database(
        self, x_amz_target: XAmzTargetGetRelationalDatabaseOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRelationalDatabaseErrorBody]:
        """Returns information about a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabase"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_blueprints(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBlueprintsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseBlueprintsErrorBody]:
        """Returns a list of available database blueprints in Amazon Lightsail. A blueprint describes the major engine
        version of a database. You can use a blueprint ID to create a new database that runs a specific database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseBlueprints"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseBlueprintsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_blueprints_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_bundles(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBundlesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseBundlesErrorBody]:
        """Returns the list of bundles that are available in Amazon Lightsail. A bundle describes the performance
        specifications for a database. You can use a bundle ID to create a new database with explicit performance
        specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseBundles"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseBundlesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_bundles_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseEventsErrorBody]:
        """Returns a list of events for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseEvents"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_events_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_log_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseLogEventsErrorBody]:
        """Returns a list of log events for a database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseLogEvents"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseLogEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_log_events_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_log_streams(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogStreamsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseLogStreamsErrorBody]:
        """Returns a list of available log streams for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseLogStreams"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseLogStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_log_streams_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_master_user_password(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseMasterUserPasswordErrorBody]:
        """Returns the current, previous, or pending versions of the master user password for a Lightsail database. The
        GetRelationalDatabaseMasterUserPassword operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseMasterUserPassword"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_master_user_password_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_metric_data(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMetricDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseMetricDataErrorBody]:
        """Returns the data points of the specified metric for a database in Amazon Lightsail. Metrics report the
        utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly
        to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseMetricData"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseParametersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseParametersErrorBody]:
        """Returns all of the runtime parameters offered by the underlying database software, or engine, for a specific
        database in Amazon Lightsail. In addition to the parameter names and values, this operation returns other
        information about each parameter. This information includes whether changes require a reboot, whether the
        parameter is modifiable, the allowed values, and the data types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseParameters"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_parameters_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseSnapshotErrorBody]:
        """Returns information about a specific database snapshot in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseSnapshot"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_relational_database_snapshots(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseSnapshotsErrorBody]:
        """Returns information about all of your database snapshots in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseSnapshots"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_database_snapshots_error_mapper,
            request_options=request_options,
        )

    def get_relational_databases(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabasesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabasesErrorBody]:
        """Returns information about all of your databases in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabases"),
            headers=[
                param[XAmzTargetGetRelationalDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_relational_databases_error_mapper,
            request_options=request_options,
        )

    def reboot_relational_database2(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootRelationalDatabase2ErrorBody]:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootRelationalDatabase"),
            headers=[
                param[XAmzTargetRebootRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_relational_database2_error_mapper,
            request_options=request_options,
        )

    def start_relational_database(
        self,
        x_amz_target: XAmzTargetStartRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartRelationalDatabaseErrorBody]:
        """Starts a specific database from a stopped state in Amazon Lightsail. To restart a database, use the reboot
        relational database operation. The start relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartRelationalDatabase"),
            headers=[
                param[XAmzTargetStartRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_relational_database_error_mapper,
            request_options=request_options,
        )

    def stop_relational_database(
        self,
        x_amz_target: XAmzTargetStopRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopRelationalDatabaseErrorBody]:
        """Stops a specific database that is currently running in Amazon Lightsail. If you don't manually start your
        database instance after it has been stopped for seven consecutive days, Amazon Lightsail automatically starts it
        for you. This action helps ensure that your database instance doesn't fall behind on any required maintenance
        updates. The stop relational database operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopRelationalDatabase"),
            headers=[
                param[XAmzTargetStopRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_relational_database_error_mapper,
            request_options=request_options,
        )

    def update_relational_database(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRelationalDatabaseErrorBody]:
        """Allows the update of one or more attributes of a database in Amazon Lightsail. Updates are applied
        immediately, or in cases where the updates could result in an outage, are applied during the database's
        predefined maintenance window. The update relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRelationalDatabase"),
            headers=[
                param[XAmzTargetUpdateRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_relational_database_error_mapper,
            request_options=request_options,
        )

    def update_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseParametersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRelationalDatabaseParametersErrorBody]:
        """Allows the update of one or more parameters of a database in Amazon Lightsail. Parameter updates don't cause
        outages; therefore, their application is not subject to the preferred maintenance window. However, there are two
        ways in which parameter updates are applied: dynamic or pending-reboot. Parameters marked with a dynamic apply
        type are applied immediately. Parameters marked with a pending-reboot apply type are applied only after the
        database is rebooted using the reboot relational database operation. The update relational database parameters
        operation supports tag-based access control via resource tags applied to the resource identified by
        relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRelationalDatabaseParameters"),
            headers=[
                param[XAmzTargetUpdateRelationalDatabaseParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_relational_database_parameters_error_mapper,
            request_options=request_options,
        )


class AsyncRelationalDatabasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_relational_database(
        self,
        x_amz_target: XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRelationalDatabaseErrorBody]:
        """Creates a new database in Amazon Lightsail. The create relational database operation supports tag-based
        access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRelationalDatabase"),
            headers=[
                param[XAmzTargetAmazonLightsailRelationalDatabasesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_relational_database_error_mapper,
            request_options=request_options,
        )

    async def create_relational_database_from_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRelationalDatabaseFromSnapshotErrorBody]:
        """Creates a new database from an existing database snapshot in Amazon Lightsail. You can create a new database
        from a snapshot in if something goes wrong with your original database, or to change it to a different plan,
        such as a high availability or standard plan. The create relational database from snapshot operation supports
        tag-based access control via request tags and resource tags applied to the resource identified by
        relationalDatabaseSnapshotName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRelationalDatabaseFromSnapshot"),
            headers=[
                param[XAmzTargetCreateRelationalDatabaseFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_relational_database_from_snapshot_error_mapper,
            request_options=request_options,
        )

    async def create_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetCreateRelationalDatabaseSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRelationalDatabaseSnapshotErrorBody]:
        """Creates a snapshot of your database in Amazon Lightsail. You can use snapshots for backups, to make copies of
        a database, and to save data before deleting a database. The create relational database snapshot operation
        supports tag-based access control via request tags. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRelationalDatabaseSnapshot"),
            headers=[
                param[XAmzTargetCreateRelationalDatabaseSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_relational_database_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_relational_database(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRelationalDatabaseErrorBody]:
        """Deletes a database in Amazon Lightsail. The delete relational database operation supports tag-based access
        control via resource tags applied to the resource identified by relationalDatabaseName. For more information,
        see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRelationalDatabase"),
            headers=[
                param[XAmzTargetDeleteRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_relational_database_error_mapper,
            request_options=request_options,
        )

    async def delete_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetDeleteRelationalDatabaseSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRelationalDatabaseSnapshotErrorBody]:
        """Deletes a database snapshot in Amazon Lightsail. The delete relational database snapshot operation supports
        tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For
        more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRelationalDatabaseSnapshot"),
            headers=[
                param[XAmzTargetDeleteRelationalDatabaseSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_relational_database_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseErrorBody]:
        """Returns information about a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabase"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_blueprints(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBlueprintsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseBlueprintsErrorBody]:
        """Returns a list of available database blueprints in Amazon Lightsail. A blueprint describes the major engine
        version of a database. You can use a blueprint ID to create a new database that runs a specific database engine.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseBlueprints"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseBlueprintsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_blueprints_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_bundles(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseBundlesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseBundlesErrorBody]:
        """Returns the list of bundles that are available in Amazon Lightsail. A bundle describes the performance
        specifications for a database. You can use a bundle ID to create a new database with explicit performance
        specifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseBundles"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseBundlesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_bundles_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseEventsErrorBody]:
        """Returns a list of events for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseEvents"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_events_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_log_events(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseLogEventsErrorBody]:
        """Returns a list of log events for a database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseLogEvents"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseLogEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_log_events_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_log_streams(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseLogStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseLogStreamsErrorBody]:
        """Returns a list of available log streams for a specific database in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseLogStreams"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseLogStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_log_streams_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_master_user_password(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseMasterUserPasswordErrorBody]:
        """Returns the current, previous, or pending versions of the master user password for a Lightsail database. The
        GetRelationalDatabaseMasterUserPassword operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseMasterUserPassword"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseMasterUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_master_user_password_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_metric_data(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseMetricDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseMetricDataErrorBody]:
        """Returns the data points of the specified metric for a database in Amazon Lightsail. Metrics report the
        utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly
        to maintain the reliability, availability, and performance of your resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseMetricData"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseMetricDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseParametersErrorBody]:
        """Returns all of the runtime parameters offered by the underlying database software, or engine, for a specific
        database in Amazon Lightsail. In addition to the parameter names and values, this operation returns other
        information about each parameter. This information includes whether changes require a reboot, whether the
        parameter is modifiable, the allowed values, and the data types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseParameters"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_parameters_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_snapshot(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseSnapshotErrorBody]:
        """Returns information about a specific database snapshot in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseSnapshot"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_relational_database_snapshots(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabaseSnapshotsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabaseSnapshotsErrorBody]:
        """Returns information about all of your database snapshots in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabaseSnapshots"),
            headers=[
                param[XAmzTargetGetRelationalDatabaseSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_database_snapshots_error_mapper,
            request_options=request_options,
        )

    async def get_relational_databases(
        self,
        x_amz_target: XAmzTargetGetRelationalDatabasesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRelationalDatabasesErrorBody]:
        """Returns information about all of your databases in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRelationalDatabases"),
            headers=[
                param[XAmzTargetGetRelationalDatabasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_relational_databases_error_mapper,
            request_options=request_options,
        )

    async def reboot_relational_database2(
        self,
        x_amz_target: XAmzTargetRebootRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootRelationalDatabase2ErrorBody]:
        """Restarts a specific database in Amazon Lightsail. The reboot relational database operation supports tag-based
        access control via resource tags applied to the resource identified by relationalDatabaseName. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RebootRelationalDatabase"),
            headers=[
                param[XAmzTargetRebootRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_relational_database2_error_mapper,
            request_options=request_options,
        )

    async def start_relational_database(
        self,
        x_amz_target: XAmzTargetStartRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartRelationalDatabaseErrorBody]:
        """Starts a specific database from a stopped state in Amazon Lightsail. To restart a database, use the reboot
        relational database operation. The start relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartRelationalDatabase"),
            headers=[
                param[XAmzTargetStartRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_relational_database_error_mapper,
            request_options=request_options,
        )

    async def stop_relational_database(
        self,
        x_amz_target: XAmzTargetStopRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopRelationalDatabaseErrorBody]:
        """Stops a specific database that is currently running in Amazon Lightsail. If you don't manually start your
        database instance after it has been stopped for seven consecutive days, Amazon Lightsail automatically starts it
        for you. This action helps ensure that your database instance doesn't fall behind on any required maintenance
        updates. The stop relational database operation supports tag-based access control via resource tags applied to
        the resource identified by relationalDatabaseName. For more information, see the Amazon Lightsail Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopRelationalDatabase"),
            headers=[
                param[XAmzTargetStopRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_relational_database_error_mapper,
            request_options=request_options,
        )

    async def update_relational_database(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRelationalDatabaseErrorBody]:
        """Allows the update of one or more attributes of a database in Amazon Lightsail. Updates are applied
        immediately, or in cases where the updates could result in an outage, are applied during the database's
        predefined maintenance window. The update relational database operation supports tag-based access control via
        resource tags applied to the resource identified by relationalDatabaseName. For more information, see the Amazon
        Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRelationalDatabase"),
            headers=[
                param[XAmzTargetUpdateRelationalDatabaseOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_relational_database_error_mapper,
            request_options=request_options,
        )

    async def update_relational_database_parameters(
        self,
        x_amz_target: XAmzTargetUpdateRelationalDatabaseParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRelationalDatabaseParametersErrorBody]:
        """Allows the update of one or more parameters of a database in Amazon Lightsail. Parameter updates don't cause
        outages; therefore, their application is not subject to the preferred maintenance window. However, there are two
        ways in which parameter updates are applied: dynamic or pending-reboot. Parameters marked with a dynamic apply
        type are applied immediately. Parameters marked with a pending-reboot apply type are applied only after the
        database is rebooted using the reboot relational database operation. The update relational database parameters
        operation supports tag-based access control via resource tags applied to the resource identified by
        relationalDatabaseName. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRelationalDatabaseParameters"),
            headers=[
                param[XAmzTargetUpdateRelationalDatabaseParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_relational_database_parameters_error_mapper,
            request_options=request_options,
        )
