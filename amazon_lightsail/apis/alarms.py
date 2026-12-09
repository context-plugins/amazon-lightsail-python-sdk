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
from ..errors.delete_alarm_error import DeleteAlarmErrorBody, delete_alarm_error_mapper
from ..errors.get_alarms_error import GetAlarmsErrorBody, get_alarms_error_mapper
from ..errors.put_alarm_error import PutAlarmErrorBody, put_alarm_error_mapper
from ..errors.test_alarm_error import TestAlarmErrorBody, test_alarm_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_alarms_api import XAmzTargetAmazonLightsailAlarmsApiOrStr
from ..models.enums.x_amz_target_get_alarms import XAmzTargetGetAlarmsOrStr
from ..models.enums.x_amz_target_put_alarm import XAmzTargetPutAlarmOrStr
from ..models.enums.x_amz_target_test_alarm import XAmzTargetTestAlarmOrStr
from ..server.server import Server


class Alarms:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AlarmsWithRawResponse(client, server, auth)

    def delete_alarm(
        self,
        x_amz_target: XAmzTargetAmazonLightsailAlarmsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an alarm. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_alarm(x_amz_target, request_options=request_options))

    def get_alarms(
        self, x_amz_target: XAmzTargetGetAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the configured alarms. Specify an alarm name in your request to return information
        about a specific alarm, or specify a monitored resource name to return information about all alarms for a
        specific resource. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_alarms(x_amz_target, request_options=request_options))

    def put_alarm(
        self, x_amz_target: XAmzTargetPutAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm, and associates it with the specified metric. An alarm is used to monitor a
        single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS
        text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon
        Lightsail. When this action creates an alarm, the alarm state is immediately set to INSUFFICIENT_DATA. The alarm
        is then evaluated and its state is set appropriately. Any actions associated with the new state are then
        executed. When you update an existing alarm, its state is left unchanged, but the update completely overwrites
        the previous configuration of the alarm. The alarm is then evaluated with the updated configuration. The put
        alarm operation supports tag-based access control via request tags. For more information, see the Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_alarm(x_amz_target, request_options=request_options))

    def test_alarm(
        self, x_amz_target: XAmzTargetTestAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Tests an alarm by displaying a banner on the Amazon Lightsail console. If a notification trigger is
        configured for the specified alarm, the test also sends a notification to the notification protocol (Email
        and/or SMS) configured for the alarm. An alarm is used to monitor a single metric for one of your resources.
        When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on
        the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_alarm(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AlarmsWithRawResponse:
        return self._with_raw_response


class AsyncAlarms:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAlarmsWithRawResponse(client, server, auth)

    async def delete_alarm(
        self,
        x_amz_target: XAmzTargetAmazonLightsailAlarmsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an alarm. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_alarm(x_amz_target, request_options=request_options))

    async def get_alarms(
        self, x_amz_target: XAmzTargetGetAlarmsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the configured alarms. Specify an alarm name in your request to return information
        about a specific alarm, or specify a monitored resource name to return information about all alarms for a
        specific resource. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_alarms(x_amz_target, request_options=request_options))

    async def put_alarm(
        self, x_amz_target: XAmzTargetPutAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an alarm, and associates it with the specified metric. An alarm is used to monitor a
        single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS
        text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon
        Lightsail. When this action creates an alarm, the alarm state is immediately set to INSUFFICIENT_DATA. The alarm
        is then evaluated and its state is set appropriately. Any actions associated with the new state are then
        executed. When you update an existing alarm, its state is left unchanged, but the update completely overwrites
        the previous configuration of the alarm. The alarm is then evaluated with the updated configuration. The put
        alarm operation supports tag-based access control via request tags. For more information, see the Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_alarm(x_amz_target, request_options=request_options))

    async def test_alarm(
        self, x_amz_target: XAmzTargetTestAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Tests an alarm by displaying a banner on the Amazon Lightsail console. If a notification trigger is
        configured for the specified alarm, the test also sends a notification to the notification protocol (Email
        and/or SMS) configured for the alarm. An alarm is used to monitor a single metric for one of your resources.
        When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on
        the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_alarm(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAlarmsWithRawResponse:
        return self._with_raw_response


class AlarmsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_alarm(
        self,
        x_amz_target: XAmzTargetAmazonLightsailAlarmsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAlarmErrorBody]:
        """Deletes an alarm. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAlarm"),
            headers=[
                param[XAmzTargetAmazonLightsailAlarmsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_alarm_error_mapper,
            request_options=request_options,
        )

    def get_alarms(
        self, x_amz_target: XAmzTargetGetAlarmsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAlarmsErrorBody]:
        """Returns information about the configured alarms. Specify an alarm name in your request to return information
        about a specific alarm, or specify a monitored resource name to return information about all alarms for a
        specific resource. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAlarms"),
            headers=[
                param[XAmzTargetGetAlarmsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_alarms_error_mapper,
            request_options=request_options,
        )

    def put_alarm(
        self, x_amz_target: XAmzTargetPutAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAlarmErrorBody]:
        """Creates or updates an alarm, and associates it with the specified metric. An alarm is used to monitor a
        single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS
        text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon
        Lightsail. When this action creates an alarm, the alarm state is immediately set to INSUFFICIENT_DATA. The alarm
        is then evaluated and its state is set appropriately. Any actions associated with the new state are then
        executed. When you update an existing alarm, its state is left unchanged, but the update completely overwrites
        the previous configuration of the alarm. The alarm is then evaluated with the updated configuration. The put
        alarm operation supports tag-based access control via request tags. For more information, see the Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAlarm"),
            headers=[
                param[XAmzTargetPutAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_alarm_error_mapper,
            request_options=request_options,
        )

    def test_alarm(
        self, x_amz_target: XAmzTargetTestAlarmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestAlarmErrorBody]:
        """Tests an alarm by displaying a banner on the Amazon Lightsail console. If a notification trigger is
        configured for the specified alarm, the test also sends a notification to the notification protocol (Email
        and/or SMS) configured for the alarm. An alarm is used to monitor a single metric for one of your resources.
        When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on
        the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestAlarm"),
            headers=[
                param[XAmzTargetTestAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_alarm_error_mapper,
            request_options=request_options,
        )


class AsyncAlarmsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_alarm(
        self,
        x_amz_target: XAmzTargetAmazonLightsailAlarmsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAlarmErrorBody]:
        """Deletes an alarm. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAlarm"),
            headers=[
                param[XAmzTargetAmazonLightsailAlarmsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_alarm_error_mapper,
            request_options=request_options,
        )

    async def get_alarms(
        self, x_amz_target: XAmzTargetGetAlarmsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAlarmsErrorBody]:
        """Returns information about the configured alarms. Specify an alarm name in your request to return information
        about a specific alarm, or specify a monitored resource name to return information about all alarms for a
        specific resource. An alarm is used to monitor a single metric for one of your resources. When a metric
        condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon
        Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAlarms"),
            headers=[
                param[XAmzTargetGetAlarmsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_alarms_error_mapper,
            request_options=request_options,
        )

    async def put_alarm(
        self, x_amz_target: XAmzTargetPutAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAlarmErrorBody]:
        """Creates or updates an alarm, and associates it with the specified metric. An alarm is used to monitor a
        single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS
        text message, and a banner displayed on the Amazon Lightsail console. For more information, see Alarms in Amazon
        Lightsail. When this action creates an alarm, the alarm state is immediately set to INSUFFICIENT_DATA. The alarm
        is then evaluated and its state is set appropriately. Any actions associated with the new state are then
        executed. When you update an existing alarm, its state is left unchanged, but the update completely overwrites
        the previous configuration of the alarm. The alarm is then evaluated with the updated configuration. The put
        alarm operation supports tag-based access control via request tags. For more information, see the Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAlarm"),
            headers=[
                param[XAmzTargetPutAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_alarm_error_mapper,
            request_options=request_options,
        )

    async def test_alarm(
        self, x_amz_target: XAmzTargetTestAlarmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestAlarmErrorBody]:
        """Tests an alarm by displaying a banner on the Amazon Lightsail console. If a notification trigger is
        configured for the specified alarm, the test also sends a notification to the notification protocol (Email
        and/or SMS) configured for the alarm. An alarm is used to monitor a single metric for one of your resources.
        When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on
        the Amazon Lightsail console. For more information, see Alarms in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestAlarm"),
            headers=[
                param[XAmzTargetTestAlarmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_alarm_error_mapper,
            request_options=request_options,
        )
