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
from ..errors.create_contact_method_error import CreateContactMethodErrorBody, create_contact_method_error_mapper
from ..errors.delete_contact_method_error import DeleteContactMethodErrorBody, delete_contact_method_error_mapper
from ..errors.get_contact_methods_error import GetContactMethodsErrorBody, get_contact_methods_error_mapper
from ..errors.send_contact_method_verification_error import (
    SendContactMethodVerificationErrorBody,
    send_contact_method_verification_error_mapper,
)
from ..models.enums.x_amz_target_amazon_lightsail_contact_methods_api import (
    XAmzTargetAmazonLightsailContactMethodsApiOrStr,
)
from ..models.enums.x_amz_target_delete_contact_method import XAmzTargetDeleteContactMethodOrStr
from ..models.enums.x_amz_target_get_contact_methods import XAmzTargetGetContactMethodsOrStr
from ..models.enums.x_amz_target_send_contact_method_verification import XAmzTargetSendContactMethodVerificationOrStr
from ..server.server import Server


class ContactMethods:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactMethodsWithRawResponse(client, server, auth)

    def create_contact_method(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContactMethodsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an email or SMS text message contact method. A contact method is used to send you notifications about
        your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in
        each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services
        Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications
        in Amazon Lightsail. The create contact method operation supports tag-based access control via request tags. For
        more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_contact_method(x_amz_target, request_options=request_options))

    def delete_contact_method(
        self, x_amz_target: XAmzTargetDeleteContactMethodOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a contact method. A contact method is used to send you notifications about your Amazon Lightsail
        resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services
        Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages
        cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_contact_method(x_amz_target, request_options=request_options))

    def get_contact_methods(
        self, x_amz_target: XAmzTargetGetContactMethodsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the configured contact methods. Specify a protocol in your request to return
        information about a specific contact method. A contact method is used to send you notifications about your
        Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each
        Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions,
        and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in
        Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_contact_methods(x_amz_target, request_options=request_options))

    def send_contact_method_verification(
        self,
        x_amz_target: XAmzTargetSendContactMethodVerificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sends a verification request to an email contact method to ensure it's owned by the requester. SMS contact
        methods don't need to be verified. A contact method is used to send you notifications about your Amazon
        Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web
        Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text
        messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.
        A verification request is sent to the contact method when you initially create it. Use this action to send
        another verification request if a previous verification request was deleted, or has expired. Notifications are
        not sent to an email contact method until after it is verified, and confirmed as valid.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.send_contact_method_verification(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ContactMethodsWithRawResponse:
        return self._with_raw_response


class AsyncContactMethods:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactMethodsWithRawResponse(client, server, auth)

    async def create_contact_method(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContactMethodsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an email or SMS text message contact method. A contact method is used to send you notifications about
        your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in
        each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services
        Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications
        in Amazon Lightsail. The create contact method operation supports tag-based access control via request tags. For
        more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_method(x_amz_target, request_options=request_options)
        )

    async def delete_contact_method(
        self,
        x_amz_target: XAmzTargetDeleteContactMethodOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a contact method. A contact method is used to send you notifications about your Amazon Lightsail
        resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services
        Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages
        cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_method(x_amz_target, request_options=request_options)
        )

    async def get_contact_methods(
        self,
        x_amz_target: XAmzTargetGetContactMethodsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the configured contact methods. Specify a protocol in your request to return
        information about a specific contact method. A contact method is used to send you notifications about your
        Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each
        Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions,
        and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in
        Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_contact_methods(x_amz_target, request_options=request_options))

    async def send_contact_method_verification(
        self,
        x_amz_target: XAmzTargetSendContactMethodVerificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sends a verification request to an email contact method to ensure it's owned by the requester. SMS contact
        methods don't need to be verified. A contact method is used to send you notifications about your Amazon
        Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web
        Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text
        messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.
        A verification request is sent to the contact method when you initially create it. Use this action to send
        another verification request if a previous verification request was deleted, or has expired. Notifications are
        not sent to an email contact method until after it is verified, and confirmed as valid.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; OperationFailureException NotFoundException
                RegionSetupInProgressException ServiceException UnauthenticatedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.send_contact_method_verification(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContactMethodsWithRawResponse:
        return self._with_raw_response


class ContactMethodsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_contact_method(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContactMethodsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContactMethodErrorBody]:
        """Creates an email or SMS text message contact method. A contact method is used to send you notifications about
        your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in
        each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services
        Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications
        in Amazon Lightsail. The create contact method operation supports tag-based access control via request tags. For
        more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContactMethod"),
            headers=[
                param[XAmzTargetAmazonLightsailContactMethodsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_contact_method_error_mapper,
            request_options=request_options,
        )

    def delete_contact_method(
        self, x_amz_target: XAmzTargetDeleteContactMethodOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContactMethodErrorBody]:
        """Deletes a contact method. A contact method is used to send you notifications about your Amazon Lightsail
        resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services
        Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages
        cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContactMethod"),
            headers=[
                param[XAmzTargetDeleteContactMethodOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_contact_method_error_mapper,
            request_options=request_options,
        )

    def get_contact_methods(
        self, x_amz_target: XAmzTargetGetContactMethodsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContactMethodsErrorBody]:
        """Returns information about the configured contact methods. Specify a protocol in your request to return
        information about a specific contact method. A contact method is used to send you notifications about your
        Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each
        Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions,
        and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in
        Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContactMethods"),
            headers=[
                param[XAmzTargetGetContactMethodsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_contact_methods_error_mapper,
            request_options=request_options,
        )

    def send_contact_method_verification(
        self,
        x_amz_target: XAmzTargetSendContactMethodVerificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SendContactMethodVerificationErrorBody]:
        """Sends a verification request to an email contact method to ensure it's owned by the requester. SMS contact
        methods don't need to be verified. A contact method is used to send you notifications about your Amazon
        Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web
        Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text
        messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.
        A verification request is sent to the contact method when you initially create it. Use this action to send
        another verification request if a previous verification request was deleted, or has expired. Notifications are
        not sent to an email contact method until after it is verified, and confirmed as valid.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SendContactMethodVerification"),
            headers=[
                param[XAmzTargetSendContactMethodVerificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=send_contact_method_verification_error_mapper,
            request_options=request_options,
        )


class AsyncContactMethodsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_contact_method(
        self,
        x_amz_target: XAmzTargetAmazonLightsailContactMethodsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContactMethodErrorBody]:
        """Creates an email or SMS text message contact method. A contact method is used to send you notifications about
        your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in
        each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services
        Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications
        in Amazon Lightsail. The create contact method operation supports tag-based access control via request tags. For
        more information, see the Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContactMethod"),
            headers=[
                param[XAmzTargetAmazonLightsailContactMethodsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_contact_method_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_method(
        self,
        x_amz_target: XAmzTargetDeleteContactMethodOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContactMethodErrorBody]:
        """Deletes a contact method. A contact method is used to send you notifications about your Amazon Lightsail
        resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services
        Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages
        cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContactMethod"),
            headers=[
                param[XAmzTargetDeleteContactMethodOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_contact_method_error_mapper,
            request_options=request_options,
        )

    async def get_contact_methods(
        self,
        x_amz_target: XAmzTargetGetContactMethodsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContactMethodsErrorBody]:
        """Returns information about the configured contact methods. Specify a protocol in your request to return
        information about a specific contact method. A contact method is used to send you notifications about your
        Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each
        Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions,
        and SMS text messages cannot be sent to some countries/regions. For more information, see Notifications in
        Amazon Lightsail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContactMethods"),
            headers=[
                param[XAmzTargetGetContactMethodsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_contact_methods_error_mapper,
            request_options=request_options,
        )

    async def send_contact_method_verification(
        self,
        x_amz_target: XAmzTargetSendContactMethodVerificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SendContactMethodVerificationErrorBody]:
        """Sends a verification request to an email contact method to ensure it's owned by the requester. SMS contact
        methods don't need to be verified. A contact method is used to send you notifications about your Amazon
        Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web
        Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text
        messages cannot be sent to some countries/regions. For more information, see Notifications in Amazon Lightsail.
        A verification request is sent to the contact method when you initially create it. Use this action to send
        another verification request if a previous verification request was deleted, or has expired. Notifications are
        not sent to an email contact method until after it is verified, and confirmed as valid.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SendContactMethodVerification"),
            headers=[
                param[XAmzTargetSendContactMethodVerificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=send_contact_method_verification_error_mapper,
            request_options=request_options,
        )
