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
from ..errors.create_domain_entry_error import CreateDomainEntryErrorBody, create_domain_entry_error_mapper
from ..errors.create_domain_error import CreateDomainErrorBody, create_domain_error_mapper
from ..errors.delete_domain_entry_error import DeleteDomainEntryErrorBody, delete_domain_entry_error_mapper
from ..errors.delete_domain_error import DeleteDomainErrorBody, delete_domain_error_mapper
from ..errors.get_domain_error import GetDomainErrorBody, get_domain_error_mapper
from ..errors.get_domains_error import GetDomainsErrorBody, get_domains_error_mapper
from ..errors.update_domain_entry_error import UpdateDomainEntryErrorBody, update_domain_entry_error_mapper
from ..models.enums.x_amz_target_amazon_lightsail_domains_api import XAmzTargetAmazonLightsailDomainsApiOrStr
from ..models.enums.x_amz_target_create_domain_entry import XAmzTargetCreateDomainEntryOrStr
from ..models.enums.x_amz_target_delete_domain import XAmzTargetDeleteDomainOrStr
from ..models.enums.x_amz_target_delete_domain_entry import XAmzTargetDeleteDomainEntryOrStr
from ..models.enums.x_amz_target_get_domain import XAmzTargetGetDomainOrStr
from ..models.enums.x_amz_target_get_domains import XAmzTargetGetDomainsOrStr
from ..models.enums.x_amz_target_update_domain_entry import XAmzTargetUpdateDomainEntryOrStr
from ..server.server import Server


class Domains:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainsWithRawResponse(client, server, auth)

    def create_domain(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDomainsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a domain resource for the specified domain (example.com). The create domain operation supports
        tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.create_domain(x_amz_target, request_options=request_options))

    def create_domain_entry(
        self, x_amz_target: XAmzTargetCreateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates one of the following domain name system (DNS) records in a domain DNS zone: Address (A), canonical
        name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text
        (TXT). The create domain entry operation supports tag-based access control via resource tags applied to the
        resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.create_domain_entry(x_amz_target, request_options=request_options))

    def delete_domain(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified domain recordset and all of its domain records. The delete domain operation supports
        tag-based access control via resource tags applied to the resource identified by domain name. For more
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
        return unwrap(self._with_raw_response.delete_domain(x_amz_target, request_options=request_options))

    def delete_domain_entry(
        self, x_amz_target: XAmzTargetDeleteDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specific domain entry. The delete domain entry operation supports tag-based access control via
        resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail
        Developer Guide.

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
        return unwrap(self._with_raw_response.delete_domain_entry(x_amz_target, request_options=request_options))

    def get_domain(
        self, x_amz_target: XAmzTargetGetDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific domain recordset.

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
        return unwrap(self._with_raw_response.get_domain(x_amz_target, request_options=request_options))

    def get_domains(
        self, x_amz_target: XAmzTargetGetDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all domains in the user's account.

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
        return unwrap(self._with_raw_response.get_domains(x_amz_target, request_options=request_options))

    def update_domain_entry(
        self, x_amz_target: XAmzTargetUpdateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a domain recordset after it is created. The update domain entry operation supports tag-based access
        control via resource tags applied to the resource identified by domain name. For more information, see the
        Amazon Lightsail Developer Guide.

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
        return unwrap(self._with_raw_response.update_domain_entry(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DomainsWithRawResponse:
        return self._with_raw_response


class AsyncDomains:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainsWithRawResponse(client, server, auth)

    async def create_domain(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDomainsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a domain resource for the specified domain (example.com). The create domain operation supports
        tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.create_domain(x_amz_target, request_options=request_options))

    async def create_domain_entry(
        self,
        x_amz_target: XAmzTargetCreateDomainEntryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one of the following domain name system (DNS) records in a domain DNS zone: Address (A), canonical
        name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text
        (TXT). The create domain entry operation supports tag-based access control via resource tags applied to the
        resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.create_domain_entry(x_amz_target, request_options=request_options))

    async def delete_domain(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified domain recordset and all of its domain records. The delete domain operation supports
        tag-based access control via resource tags applied to the resource identified by domain name. For more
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
        return unwrap(await self._with_raw_response.delete_domain(x_amz_target, request_options=request_options))

    async def delete_domain_entry(
        self,
        x_amz_target: XAmzTargetDeleteDomainEntryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specific domain entry. The delete domain entry operation supports tag-based access control via
        resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail
        Developer Guide.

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
        return unwrap(await self._with_raw_response.delete_domain_entry(x_amz_target, request_options=request_options))

    async def get_domain(
        self, x_amz_target: XAmzTargetGetDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specific domain recordset.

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
        return unwrap(await self._with_raw_response.get_domain(x_amz_target, request_options=request_options))

    async def get_domains(
        self, x_amz_target: XAmzTargetGetDomainsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all domains in the user's account.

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
        return unwrap(await self._with_raw_response.get_domains(x_amz_target, request_options=request_options))

    async def update_domain_entry(
        self,
        x_amz_target: XAmzTargetUpdateDomainEntryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a domain recordset after it is created. The update domain entry operation supports tag-based access
        control via resource tags applied to the resource identified by domain name. For more information, see the
        Amazon Lightsail Developer Guide.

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
        return unwrap(await self._with_raw_response.update_domain_entry(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDomainsWithRawResponse:
        return self._with_raw_response


class DomainsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDomainsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDomainErrorBody]:
        """Creates a domain resource for the specified domain (example.com). The create domain operation supports
        tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDomain"),
            headers=[
                param[XAmzTargetAmazonLightsailDomainsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    def create_domain_entry(
        self, x_amz_target: XAmzTargetCreateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDomainEntryErrorBody]:
        """Creates one of the following domain name system (DNS) records in a domain DNS zone: Address (A), canonical
        name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text
        (TXT). The create domain entry operation supports tag-based access control via resource tags applied to the
        resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDomainEntry"),
            headers=[
                param[XAmzTargetCreateDomainEntryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_domain_entry_error_mapper,
            request_options=request_options,
        )

    def delete_domain(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDomainErrorBody]:
        """Deletes the specified domain recordset and all of its domain records. The delete domain operation supports
        tag-based access control via resource tags applied to the resource identified by domain name. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDomain"),
            headers=[
                param[XAmzTargetDeleteDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    def delete_domain_entry(
        self, x_amz_target: XAmzTargetDeleteDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDomainEntryErrorBody]:
        """Deletes a specific domain entry. The delete domain entry operation supports tag-based access control via
        resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDomainEntry"),
            headers=[
                param[XAmzTargetDeleteDomainEntryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_domain_entry_error_mapper,
            request_options=request_options,
        )

    def get_domain(
        self, x_amz_target: XAmzTargetGetDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDomainErrorBody]:
        """Returns information about a specific domain recordset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDomain"),
            headers=[
                param[XAmzTargetGetDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    def get_domains(
        self, x_amz_target: XAmzTargetGetDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDomainsErrorBody]:
        """Returns a list of all domains in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDomains"),
            headers=[
                param[XAmzTargetGetDomainsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_domains_error_mapper,
            request_options=request_options,
        )

    def update_domain_entry(
        self, x_amz_target: XAmzTargetUpdateDomainEntryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDomainEntryErrorBody]:
        """Updates a domain recordset after it is created. The update domain entry operation supports tag-based access
        control via resource tags applied to the resource identified by domain name. For more information, see the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDomainEntry"),
            headers=[
                param[XAmzTargetUpdateDomainEntryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_domain_entry_error_mapper,
            request_options=request_options,
        )


class AsyncDomainsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain(
        self,
        x_amz_target: XAmzTargetAmazonLightsailDomainsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDomainErrorBody]:
        """Creates a domain resource for the specified domain (example.com). The create domain operation supports
        tag-based access control via request tags. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDomain"),
            headers=[
                param[XAmzTargetAmazonLightsailDomainsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    async def create_domain_entry(
        self,
        x_amz_target: XAmzTargetCreateDomainEntryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDomainEntryErrorBody]:
        """Creates one of the following domain name system (DNS) records in a domain DNS zone: Address (A), canonical
        name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text
        (TXT). The create domain entry operation supports tag-based access control via resource tags applied to the
        resource identified by domain name. For more information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDomainEntry"),
            headers=[
                param[XAmzTargetCreateDomainEntryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_domain_entry_error_mapper,
            request_options=request_options,
        )

    async def delete_domain(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDomainErrorBody]:
        """Deletes the specified domain recordset and all of its domain records. The delete domain operation supports
        tag-based access control via resource tags applied to the resource identified by domain name. For more
        information, see the Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDomain"),
            headers=[
                param[XAmzTargetDeleteDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_entry(
        self,
        x_amz_target: XAmzTargetDeleteDomainEntryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDomainEntryErrorBody]:
        """Deletes a specific domain entry. The delete domain entry operation supports tag-based access control via
        resource tags applied to the resource identified by domain name. For more information, see the Amazon Lightsail
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDomainEntry"),
            headers=[
                param[XAmzTargetDeleteDomainEntryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_domain_entry_error_mapper,
            request_options=request_options,
        )

    async def get_domain(
        self, x_amz_target: XAmzTargetGetDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDomainErrorBody]:
        """Returns information about a specific domain recordset.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDomain"),
            headers=[
                param[XAmzTargetGetDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    async def get_domains(
        self, x_amz_target: XAmzTargetGetDomainsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDomainsErrorBody]:
        """Returns a list of all domains in the user's account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDomains"),
            headers=[
                param[XAmzTargetGetDomainsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_domains_error_mapper,
            request_options=request_options,
        )

    async def update_domain_entry(
        self,
        x_amz_target: XAmzTargetUpdateDomainEntryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDomainEntryErrorBody]:
        """Updates a domain recordset after it is created. The update domain entry operation supports tag-based access
        control via resource tags applied to the resource identified by domain name. For more information, see the
        Amazon Lightsail Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDomainEntry"),
            headers=[
                param[XAmzTargetUpdateDomainEntryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_domain_entry_error_mapper,
            request_options=request_options,
        )
